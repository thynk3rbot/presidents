#!/usr/bin/env bash
# Deploy Presidential Research app to presidents.iiiai.us
# Linode: 45.56.108.96 — runs as user 'presidents', port 8420
#
# Run from repo root:
#   bash tools/presidents/deploy/linode_deploy.sh
#
# First-time setup:
#   bash tools/presidents/deploy/linode_deploy.sh --setup

set -euo pipefail

LINODE_IP="45.56.108.96"
SSH_USER="root"
APP_DIR="/opt/presidents"
SERVICE="presidents"
DOMAIN="presidents.iiiai.us"
PORT=8420

# Annie (rag-router) must already be running on the Linode at localhost:8403
ANNIE_URL="http://localhost:8403"

SETUP_MODE=false
if [[ "${1:-}" == "--setup" ]]; then
  SETUP_MODE=true
fi

echo "==> Syncing app files to ${LINODE_IP}:${APP_DIR}"

rsync -avz --delete \
  --exclude '__pycache__' \
  --exclude '*.pyc' \
  --exclude '.git' \
  tools/presidents/ \
  "${SSH_USER}@${LINODE_IP}:${APP_DIR}/"

if $SETUP_MODE; then
  echo "==> First-time setup..."
  ssh "${SSH_USER}@${LINODE_IP}" bash <<REMOTE
set -euo pipefail

echo "-- Creating system user"
id presidents &>/dev/null || useradd --system --shell /bin/false --home-dir ${APP_DIR} presidents

echo "-- Creating directories"
mkdir -p ${APP_DIR} /var/lib/presidents
chown presidents:presidents /var/lib/presidents

echo "-- Creating Python venv"
python3 -m venv ${APP_DIR}/venv
${APP_DIR}/venv/bin/pip install -q --upgrade pip
${APP_DIR}/venv/bin/pip install -q -r ${APP_DIR}/requirements.txt

echo "-- Installing systemd service"
cp ${APP_DIR}/deploy/presidents.service /etc/systemd/system/${SERVICE}.service
systemd-analyze verify /etc/systemd/system/${SERVICE}.service
systemctl daemon-reload
systemctl enable ${SERVICE}

echo "-- Installing nginx vhost"
cp ${APP_DIR}/deploy/presidents.nginx /etc/nginx/sites-available/${DOMAIN}
ln -sf /etc/nginx/sites-available/${DOMAIN} /etc/nginx/sites-enabled/
nginx -t

echo "-- Obtaining SSL certificate (Let's Encrypt)"
certbot certonly --nginx -d ${DOMAIN} --non-interactive --agree-tos -m admin@iiiai.us || \
  echo "WARNING: certbot failed — run manually: certbot --nginx -d ${DOMAIN}"

echo "-- Seeding knowledge base (last 12 presidents)"
cd ${APP_DIR}
python3 seed/seed_presidents.py

echo "-- Reloading nginx"
systemctl reload nginx

echo "-- Starting app"
systemctl start ${SERVICE}
systemctl status ${SERVICE} --no-pager

echo ""
echo "==> Setup complete. Ingest presidents KB into Annie:"
echo "    ssh ${SSH_USER}@${LINODE_IP}"
echo "    cd /opt/presidents && python3 seed/ingest_to_annie.sh"
REMOTE

else
  # Normal redeploy
  echo "==> Updating dependencies and restarting..."
  ssh "${SSH_USER}@${LINODE_IP}" bash <<REMOTE
set -euo pipefail
${APP_DIR}/venv/bin/pip install -q --upgrade -r ${APP_DIR}/requirements.txt
chown -R presidents:presidents ${APP_DIR}
systemctl restart ${SERVICE}
systemctl is-active ${SERVICE}
echo "==> ${DOMAIN} redeployed OK"
REMOTE
fi

echo ""
echo "==> Done. Site: https://${DOMAIN}"
