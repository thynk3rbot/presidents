"""Seed the us_presidents knowledge base with POC content for the last 12 presidents.

Sources cited throughout are from public-domain government archives and university
institutional scholarship — the same citable-only policy enforced by the Annie domain config.

Usage:
    python tools/presidents/seed/seed_presidents.py
"""
from __future__ import annotations

from pathlib import Path

PRESIDENTS: list[dict] = [
    {
        "slug": "36-johnson",
        "name": "Lyndon B. Johnson (1963–1969)",
        "content": """# Lyndon B. Johnson — 36th President

Source: Miller Center, University of Virginia; American Presidency Project, UC Santa Barbara

## Overview

Lyndon Baines Johnson assumed the presidency on November 22, 1963, following the assassination
of President Kennedy. He was elected to a full term in 1964, winning 61.1% of the popular
vote — the largest margin since James Monroe's era.

## Domestic Policy — The Great Society

Johnson's domestic agenda, which he called the "Great Society," represented the most ambitious
expansion of the federal government's role in American life since Franklin Roosevelt's New Deal.

Key legislation signed into law:
- Civil Rights Act of 1964 — prohibited discrimination based on race, color, religion, sex, or national origin.
- Voting Rights Act of 1965 — eliminated literacy tests and other barriers to Black voter registration.
- Medicare and Medicaid (1965) — established federal health insurance for the elderly and low-income Americans.
- Elementary and Secondary Education Act (1965) — first major federal aid to public schools.
- Immigration and Nationality Act of 1965 — abolished the national-origin quota system.
- Fair Housing Act of 1968 — prohibited discrimination in the sale or rental of housing.

Source: Congressional Record; American Presidency Project, "Remarks at the Signing of the Civil Rights Act," July 2, 1964.

## Vietnam War

Johnson escalated U.S. military involvement in Vietnam dramatically. The Gulf of Tonkin
Resolution (August 7, 1964) authorized the use of military force without a formal declaration
of war. By 1968, more than 500,000 U.S. troops were deployed in Vietnam.

The Tet Offensive (January 1968) — a coordinated North Vietnamese and Viet Cong assault on
more than 100 South Vietnamese cities — profoundly undermined public confidence in the war effort.

On March 31, 1968, Johnson announced he would not seek re-election, citing the need to devote
himself fully to the pursuit of peace.

Source: Miller Center, "Lyndon B. Johnson: Foreign Affairs"; Public Papers of the Presidents, 1968.

## Key Executive Orders and Documents

- Executive Order 11063 (1962, JFK; extended by LBJ) — Equal Opportunity in Housing
- Executive Order 11141 (1964) — Prohibiting discrimination in federal employment based on age
- Executive Order 11063 extension for federal contractors

Source: National Archives, Federal Register; American Presidency Project.
""",
    },
    {
        "slug": "37-nixon",
        "name": "Richard M. Nixon (1969–1974)",
        "content": """# Richard M. Nixon — 37th President

Source: Miller Center, University of Virginia; National Archives, Nixon Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

Richard Milhous Nixon won the presidency in 1968, campaigning on a promise to achieve "peace with honor" in Vietnam and restore law and order at home. He was re-elected in 1972 by one of the largest electoral landslides in history (520–17 electoral votes), then resigned on August 9, 1974 — the only president in U.S. history to do so — as a result of the Watergate scandal.

## Foreign Policy

Nixon's foreign policy, developed with National Security Adviser Henry Kissinger, fundamentally reshaped American geopolitics.

**Opening to China**: Nixon visited the People's Republic of China in February 1972, becoming the first sitting U.S. president to do so. The Shanghai Communiqué, signed February 28, 1972, established a framework for U.S.-China relations.

**Détente with the Soviet Union**: Nixon pursued a policy of détente (relaxation of tensions) with the USSR. In 1972 he signed SALT I (Strategic Arms Limitation Treaty), the first agreement to limit the nuclear arsenals of both superpowers.

**Vietnam**: Nixon pursued "Vietnamization" — gradually withdrawing U.S. forces while training South Vietnamese troops. The Paris Peace Accords (January 27, 1973) ended direct U.S. military involvement.

Source: National Archives, Nixon Presidential Library; Miller Center, "Richard Nixon: Foreign Affairs."

## Watergate

The Watergate scandal began with a break-in at the Democratic National Committee headquarters in the Watergate complex on June 17, 1972, carried out by operatives connected to Nixon's re-election campaign.

Senate hearings (1973) revealed the existence of a White House taping system. The Supreme Court ruled unanimously (United States v. Nixon, 1974) that Nixon must surrender the tapes. The "smoking gun" tape of June 23, 1972 revealed Nixon's direct involvement in the cover-up from its earliest days.

Nixon resigned effective August 9, 1974. Vice President Gerald Ford was sworn in as president and pardoned Nixon on September 8, 1974.

Source: Senate Select Committee on Presidential Campaign Activities, 1973; United States v. Nixon, 418 U.S. 683 (1974); National Archives.

## Domestic Policy

- Environmental Protection Agency established (1970)
- Occupational Safety and Health Administration (OSHA) established (1970)
- Clean Air Act of 1970
- Nixon imposed wage and price controls in August 1971 to combat inflation
- Ended the Bretton Woods system; dollar no longer convertible to gold (August 15, 1971)

Source: American Presidency Project; Federal Register.
""",
    },
    {
        "slug": "38-ford",
        "name": "Gerald R. Ford (1974–1977)",
        "content": """# Gerald R. Ford — 38th President

Source: Miller Center, University of Virginia; Gerald R. Ford Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

Gerald Rudolph Ford is the only person to have served as both Vice President and President without being elected to either office. He was appointed Vice President under the 25th Amendment following Spiro Agnew's resignation in 1973, then became president when Nixon resigned on August 9, 1974.

## The Nixon Pardon

On September 8, 1974, Ford issued an unconditional pardon to Richard Nixon for all offenses he had committed or might have committed while president. Ford's stated rationale was to spare the nation the trauma of a prolonged criminal trial of a former president.

The pardon was deeply unpopular. Ford's press secretary, Jerald terHorst, resigned in protest. Many historians credit the pardon with Ford's narrow defeat in the 1976 presidential election.

Source: Proclamation 4311, September 8, 1974; American Presidency Project; Gerald R. Ford Presidential Library, "The Pardon."

## Economic Policy

Ford inherited a severe economic crisis: a combination of high inflation and recession ("stagflation") worsened by the 1973 OPEC oil embargo.

Ford launched the "Whip Inflation Now" (WIN) campaign in October 1974, calling for voluntary measures by consumers and businesses. The campaign was widely mocked and largely ineffective.

Ford was generally opposed to large federal spending programs and vetoed numerous spending bills passed by the Democratic Congress — 66 vetoes in his brief tenure.

Source: Miller Center, "Gerald Ford: Domestic Affairs."

## Foreign Policy

Ford continued Nixon's détente policy with the Soviet Union. He signed the Helsinki Accords (August 1975) with 34 other nations, accepting post-World War II borders in Europe in exchange for Soviet pledges on human rights — a commitment that dissidents in Eastern Europe would invoke for decades.

The fall of Saigon occurred on April 30, 1975, during Ford's presidency, ending the Vietnam War with a North Vietnamese victory.

Source: Conference on Security and Co-operation in Europe, Final Act (Helsinki Accords), August 1975; Miller Center, "Gerald Ford: Foreign Affairs."
""",
    },
    {
        "slug": "39-carter",
        "name": "Jimmy Carter (1977–1981)",
        "content": """# Jimmy Carter — 39th President

Source: Miller Center, University of Virginia; Jimmy Carter Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

James Earl Carter Jr., a peanut farmer and former governor of Georgia, defeated incumbent Gerald Ford in 1976. His presidency was marked by significant diplomatic achievements alongside severe domestic and foreign crises that led to his defeat by Ronald Reagan in 1980.

## Diplomatic Achievements

**Camp David Accords (September 1978)**: Carter brought Egyptian President Anwar Sadat and Israeli Prime Minister Menachem Begin together at Camp David for 13 days of negotiations. The resulting accords led to the 1979 Egypt-Israel Peace Treaty — the first peace agreement between Israel and an Arab country.

**Panama Canal Treaties (1977)**: Carter negotiated treaties with Panama providing for the gradual transfer of the Panama Canal to Panamanian sovereignty by December 31, 1999.

**Normalization with China**: Carter completed the normalization of relations with the People's Republic of China (January 1, 1979), formally recognizing the PRC and withdrawing recognition from Taiwan.

Source: Miller Center, "Jimmy Carter: Foreign Affairs"; Department of State, "The Camp David Accords"; National Archives.

## Energy Crisis

Carter made energy policy a centerpiece of his presidency, calling the energy crisis the "moral equivalent of war." He signed the Energy Policy Act of 1978 and created the Department of Energy. He had solar panels installed on the White House roof (removed by Reagan, restored by Obama).

Source: American Presidency Project, Carter Address on Energy Policy, April 18, 1977.

## Iran Hostage Crisis

On November 4, 1979, Iranian revolutionaries stormed the U.S. Embassy in Tehran and took 66 Americans hostage. The crisis lasted 444 days. A military rescue mission (Operation Eagle Claw) failed catastrophically in April 1980. The hostages were released on January 20, 1981 — minutes after Reagan was inaugurated — after the Algiers Accords were signed.

Source: Miller Center, "Jimmy Carter: Foreign Affairs"; Department of State historical records.

## Human Rights as Foreign Policy

Carter made human rights a central element of U.S. foreign policy for the first time, conditioning foreign aid on recipients' human rights records.

Source: American Presidency Project, Carter's Inaugural Address, January 20, 1977.
""",
    },
    {
        "slug": "40-reagan",
        "name": "Ronald Reagan (1981–1989)",
        "content": """# Ronald Reagan — 40th President

Source: Miller Center, University of Virginia; Ronald Reagan Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

Ronald Wilson Reagan, a former actor and governor of California, won the presidency in 1980 in a landslide, carrying 44 states. He was re-elected in 1984 carrying 49 states. Reagan's presidency fundamentally shifted American domestic and foreign policy, establishing what became known as the "Reagan Revolution."

## Economic Policy — Reaganomics

Reagan's economic philosophy — sometimes called "supply-side economics" or "trickle-down economics" — centered on large tax cuts, deregulation, and reducing the size of the federal government.

The Economic Recovery Tax Act of 1981 reduced the top marginal income tax rate from 70% to 50%, and ultimately to 28% by the Tax Reform Act of 1986. Reagan argued that cutting taxes for high earners and businesses would stimulate investment and growth that would benefit all Americans.

The national debt tripled during Reagan's presidency, from roughly $994 billion in 1981 to $2.9 trillion in 1989, largely due to increased defense spending combined with tax cuts.

Source: Congressional Budget Office; Office of Management and Budget historical tables; American Presidency Project.

## Cold War and the USSR

Reagan rejected détente and pursued a more aggressive posture toward the Soviet Union, which he called "the evil empire" in a March 1983 speech.

**Strategic Defense Initiative (SDI)**: Announced March 23, 1983 — a proposed missile defense system (dubbed "Star Wars" by critics) that the USSR found deeply threatening and expensive to counter.

**Reagan Doctrine**: Supported anti-communist insurgencies in Afghanistan, Nicaragua, Angola, and elsewhere.

**Reykjavik Summit (1986)**: Reagan met with Soviet leader Mikhail Gorbachev. They came close to agreeing to eliminate all nuclear weapons before talks collapsed over SDI.

**INF Treaty (December 1987)**: Reagan and Gorbachev signed the Intermediate-Range Nuclear Forces Treaty, eliminating an entire class of nuclear weapons.

Source: Ronald Reagan Presidential Library; Miller Center, "Ronald Reagan: Foreign Affairs."

## Iran-Contra Affair

In 1986–87, it was revealed that administration officials had secretly sold arms to Iran (despite an arms embargo) and diverted profits to Contra rebels in Nicaragua (despite Congress having prohibited such aid). The Tower Commission (1987) found that Reagan had not been fully informed of the diversion. National Security Adviser John Poindexter and aide Oliver North were convicted (convictions later overturned).

Source: Report of the Congressional Committees Investigating the Iran-Contra Affair, 1987; Tower Commission Report, 1987.

## Assassination Attempt

On March 30, 1981, John Hinckley Jr. shot Reagan outside the Washington Hilton Hotel. Reagan survived after emergency surgery.

Source: National Archives; Miller Center, "Ronald Reagan: Life in Brief."
""",
    },
    {
        "slug": "41-bush",
        "name": "George H.W. Bush (1989–1993)",
        "content": """# George H.W. Bush — 41st President

Source: Miller Center, University of Virginia; George H.W. Bush Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

George Herbert Walker Bush served as Reagan's Vice President for eight years before winning the presidency in 1988. A decorated World War II naval aviator, former CIA director, and ambassador to the United Nations, Bush brought extensive foreign policy experience to the presidency. He lost re-election to Bill Clinton in 1992, partly due to a struggling economy and the third-party candidacy of H. Ross Perot.

## End of the Cold War

Bush presided over the peaceful end of the Cold War, one of the most consequential diplomatic achievements in American history.

**Fall of the Berlin Wall**: November 9, 1989. Bush resisted calls to celebrate publicly, preferring not to humiliate Gorbachev.

**German Reunification**: Bush supported the reunification of Germany within NATO — an outcome Gorbachev ultimately accepted.

**Dissolution of the Soviet Union**: December 25, 1991. Gorbachev resigned and the USSR formally dissolved. Bush delivered a televised address recognizing the independence of the former Soviet republics.

Source: Miller Center, "George H.W. Bush: Foreign Affairs"; Bush Presidential Library, "End of the Cold War."

## Gulf War (Operation Desert Storm)

On August 2, 1990, Iraq invaded Kuwait. Bush assembled an international coalition of 34 nations and secured UN Security Council authorization (Resolution 678). Congress authorized the use of force on January 12, 1991.

The air campaign began January 17, 1991. The ground offensive (February 24–28, 1991) liberated Kuwait in 100 hours. Bush chose not to advance to Baghdad, reasoning that doing so would shatter the coalition and leave the U.S. occupying a hostile country.

Source: UN Security Council Resolution 678 (1990); Joint Resolution to Authorize Use of Force Against Iraq, January 12, 1991; Miller Center, "George H.W. Bush: Foreign Affairs."

## Domestic Policy

- Americans with Disabilities Act (1990) — sweeping civil rights legislation for people with disabilities
- Clean Air Act Amendments (1990) — strengthened air pollution controls
- Budget deal of 1990 — broke Bush's "no new taxes" pledge in exchange for spending cuts; contributed to his political decline

Source: American Presidency Project; Congressional Record, 1990.
""",
    },
    {
        "slug": "42-clinton",
        "name": "Bill Clinton (1993–2001)",
        "content": """# Bill Clinton — 42nd President

Source: Miller Center, University of Virginia; William J. Clinton Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

William Jefferson Clinton, the former governor of Arkansas, won the presidency in 1992 at age 46. He was re-elected in 1996. His presidency coincided with the longest economic expansion in U.S. history, but was overshadowed by personal scandals that led to his impeachment by the House of Representatives in 1998.

## Economic Record

The U.S. economy grew every year of Clinton's presidency. Key economic indicators:
- Unemployment fell from 7.3% (January 1993) to 4.0% (November 2000)
- The federal budget moved from a deficit of $290 billion (1992) to a surplus of $236 billion (2000)
- The national debt as a percentage of GDP declined for the first time since the 1970s
- NAFTA (North American Free Trade Agreement) took effect January 1, 1994

Source: Congressional Budget Office; Bureau of Labor Statistics; Office of Management and Budget.

## Domestic Policy

- Family and Medical Leave Act (1993) — required employers to provide unpaid leave for family and medical reasons
- Brady Handgun Violence Prevention Act (1993) — mandated background checks for firearm purchases
- Don't Ask, Don't Tell policy (1993) — allowed gay and lesbian people to serve in the military if they did not disclose their sexual orientation
- Welfare reform (Personal Responsibility and Work Opportunity Act, 1996) — transformed welfare from an entitlement to a time-limited program

Source: American Presidency Project; Congressional Record.

## Foreign Policy

- NATO intervention in Bosnia-Herzegovina, culminating in the Dayton Peace Accords (November 1995)
- NATO air campaign against Yugoslavia (1999) to stop ethnic cleansing in Kosovo
- Good Friday Agreement in Northern Ireland (April 10, 1998) — Clinton played an active role in negotiations

Source: Miller Center, "Bill Clinton: Foreign Affairs"; Department of State historical records.

## Impeachment

On December 19, 1998, the House of Representatives impeached Clinton on charges of perjury before a grand jury and obstruction of justice related to his affair with White House intern Monica Lewinsky. Clinton had denied the relationship under oath in a civil deposition.

The Senate acquitted Clinton on both charges on February 12, 1999. Neither article received even a simple majority, far less the two-thirds supermajority required for conviction.

Source: House Judiciary Committee, Articles of Impeachment, December 1998; Senate Trial record, 1999.
""",
    },
    {
        "slug": "43-bush",
        "name": "George W. Bush (2001–2009)",
        "content": """# George W. Bush — 43rd President

Source: Miller Center, University of Virginia; George W. Bush Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

George Walker Bush, son of the 41st president and former governor of Texas, won the 2000 election in a contested race decided by the Supreme Court in Bush v. Gore (December 12, 2000) — a 5–4 decision stopping the Florida recount. Bush lost the popular vote to Al Gore by approximately 543,000 votes but won the Electoral College 271–266.

The September 11, 2001 terrorist attacks fundamentally shaped his presidency.

## September 11 and the War on Terror

On September 11, 2001, al-Qaeda terrorists hijacked four commercial aircraft. Two destroyed the World Trade Center towers in New York, one struck the Pentagon, and one crashed in a field in Shanksville, Pennsylvania. Nearly 3,000 people were killed.

**Authorization for Use of Military Force (AUMF)**: Passed September 18, 2001. Authorized the president to use force against those responsible for the attacks.

**War in Afghanistan (October 2001)**: U.S. forces, with NATO allies, overthrew the Taliban government that had harbored al-Qaeda. The Taliban were removed from power within weeks.

**USA PATRIOT Act (October 2001)**: Expanded government surveillance authorities.

**Department of Homeland Security (2002)**: Created by the Homeland Security Act.

Source: American Presidency Project; Congressional Record; 9/11 Commission Report (2004).

## Iraq War

Bush administration officials argued that Iraq possessed weapons of mass destruction and that Saddam Hussein's regime posed an imminent threat. Bush presented the case to the UN Security Council and to Congress.

Congress authorized the use of force against Iraq on October 16, 2002. The invasion began March 20, 2003. Baghdad fell April 9, 2003. No weapons of mass destruction were found.

The insurgency that followed the invasion proved far more costly than anticipated. The Iraq Study Group (December 2006) described the situation as "grave and deteriorating." Bush responded with a "surge" of 30,000 additional troops in 2007, which reduced violence significantly.

Source: Senate Intelligence Committee, "Report on the U.S. Intelligence Community's Prewar Intelligence Assessments on Iraq" (2004); Iraq Study Group Report (2006).

## Domestic Policy

- No Child Left Behind Act (2001) — required states to adopt standardized testing
- Bush tax cuts (2001, 2003) — reduced income, capital gains, and estate taxes
- Medicare Part D (2003) — added prescription drug coverage to Medicare
- Hurricane Katrina response (2005) — widely criticized as slow and inadequate

## 2008 Financial Crisis

The worst financial crisis since the Great Depression struck in September 2008. The Troubled Asset Relief Program (TARP), signed October 3, 2008, authorized $700 billion to stabilize the financial system.

Source: Congressional Budget Office; Federal Reserve historical records.
""",
    },
    {
        "slug": "44-obama",
        "name": "Barack Obama (2009–2017)",
        "content": """# Barack Obama — 44th President

Source: Miller Center, University of Virginia; Barack Obama Presidential Library (NARA); American Presidency Project, UC Santa Barbara

## Overview

Barack Hussein Obama, a U.S. senator from Illinois and former constitutional law professor, became the 44th president on January 20, 2009 — the first African American to hold the office. He won the Nobel Peace Prize in 2009. He was re-elected in 2012, defeating Republican Mitt Romney.

## Economic Recovery

Obama inherited the worst economic crisis since the Great Depression. He signed the American Recovery and Reinvestment Act (ARRA) on February 17, 2009 — a $787 billion stimulus package including tax cuts, infrastructure spending, and aid to states.

The U.S. economy began recovering in mid-2009. By the end of Obama's presidency:
- Unemployment had fallen from 10% (October 2009) to 4.7%
- The auto industry had been rescued by government loans to GM and Chrysler
- The Dodd-Frank Wall Street Reform and Consumer Protection Act (2010) imposed new regulations on the financial industry

Source: Congressional Budget Office; Bureau of Labor Statistics; Federal Reserve.

## Affordable Care Act (ACA)

Signed March 23, 2010, the Affordable Care Act was the most significant health care legislation since Medicare (1965). Key provisions:
- Required most Americans to obtain health insurance or pay a penalty
- Prohibited insurance companies from denying coverage based on pre-existing conditions
- Allowed children to remain on parents' insurance until age 26
- Expanded Medicaid eligibility
- Established health insurance exchanges

The Supreme Court upheld the ACA's constitutionality in NFIB v. Sebelius (2012), ruling 5–4 that the individual mandate was a valid exercise of Congress's taxing power.

Source: American Presidency Project; Congressional Record; NFIB v. Sebelius, 567 U.S. 519 (2012).

## Foreign Policy

**Osama bin Laden**: Killed by U.S. Navy SEALs (SEAL Team Six) in a raid on his compound in Abbottabad, Pakistan, on May 2, 2011.

**Nuclear deal with Iran (JCPOA)**: Signed July 14, 2015. Iran agreed to restrict its nuclear program in exchange for relief from international sanctions. (Withdrawn from by Trump in 2018.)

**Paris Climate Agreement**: Signed December 12, 2015. A landmark international accord on reducing greenhouse gas emissions.

**Cuba normalization**: Obama restored diplomatic relations with Cuba in December 2014, ending more than 50 years of estrangement.

**Drawdown in Iraq**: Withdrew combat troops from Iraq in 2011 per a Status of Forces Agreement signed by Bush.

**Afghanistan surge**: Obama ordered 30,000 additional troops to Afghanistan in December 2009, then began a gradual drawdown.

Source: Miller Center, "Barack Obama: Foreign Affairs"; Department of State records; American Presidency Project.

## Executive Actions on Immigration

Obama issued executive actions (DACA — Deferred Action for Childhood Arrivals, 2012) protecting undocumented immigrants brought to the U.S. as children from deportation. DAPA (Deferred Action for Parents of Americans, 2014) was blocked by federal courts.

Source: Department of Homeland Security; Texas v. United States, 5th Circuit, 2015.
""",
    },
    {
        "slug": "45-trump",
        "name": "Donald J. Trump — First Term (2017–2021)",
        "content": """# Donald J. Trump — 45th President (First Term)

Source: Miller Center, University of Virginia; American Presidency Project, UC Santa Barbara; Federal Register

## Overview

Donald John Trump, a businessman and television personality, won the 2016 presidential election, defeating Democratic nominee Hillary Clinton. Trump won the Electoral College 304–227 despite losing the popular vote by approximately 2.9 million votes. He is the first president with no prior military or government experience.

## Trade Policy

Trump pursued an aggressive trade policy based on "America First" principles.
- Withdrew from the Trans-Pacific Partnership (TPP) on January 23, 2017
- Imposed tariffs on steel (25%) and aluminum (10%) from most countries (Section 232, 2018)
- Launched a trade war with China, imposing tariffs on hundreds of billions of dollars of Chinese goods; China retaliated
- Renegotiated NAFTA as the United States-Mexico-Canada Agreement (USMCA), signed January 29, 2020

Source: Federal Register; Office of the United States Trade Representative; American Presidency Project.

## Tax Policy

The Tax Cuts and Jobs Act (December 22, 2017) was the most significant overhaul of the U.S. tax code since 1986:
- Reduced the corporate tax rate from 35% to 21%
- Reduced individual income tax rates across the board
- Nearly doubled the standard deduction
- Eliminated or limited several itemized deductions, including the state and local tax (SALT) deduction

Source: Congressional Budget Office; IRS; Tax Policy Center.

## Immigration

- Executive Order 13769 (January 27, 2017) — travel ban targeting nationals of several Muslim-majority countries; revised twice after court challenges; upheld by Supreme Court in Trump v. Hawaii (2018)
- "Zero tolerance" policy (2018) — led to separation of migrant children from parents at the border
- Construction of additional border barrier sections

Source: Federal Register; Trump v. Hawaii, 585 U.S. 667 (2018).

## Foreign Policy

- Withdrew from the Paris Climate Agreement (June 2017; rejoined by Biden in 2021)
- Withdrew from the JCPOA (Iran nuclear deal), May 2018; reimposed sanctions
- Abraham Accords (September 2020) — normalization agreements between Israel and the UAE, Bahrain, Sudan, and Morocco
- Killed Iranian General Qasem Soleimani in drone strike, January 3, 2020

Source: American Presidency Project; Department of State records.

## First Impeachment (2019)

The House impeached Trump on December 18, 2019, on charges of abuse of power and obstruction of Congress arising from his pressure on Ukraine to investigate political rival Joe Biden. The Senate acquitted him on both charges on February 5, 2020.

Source: House Judiciary Committee, Articles of Impeachment, December 2019; Senate Trial record, 2020.

## COVID-19 and Second Impeachment

COVID-19 pandemic struck in early 2020. Operation Warp Speed accelerated development of vaccines; two mRNA vaccines were authorized for emergency use by December 2020.

The January 6, 2021 attack on the U.S. Capitol occurred as Congress met to certify the 2020 election results. The House impeached Trump a second time on January 13, 2021, for "incitement of insurrection." The Senate acquitted him on February 13, 2021.

Source: Congressional Record; Senate Trial record; American Presidency Project.
""",
    },
    {
        "slug": "46-biden",
        "name": "Joe Biden (2021–2025)",
        "content": """# Joe Biden — 46th President

Source: Miller Center, University of Virginia; American Presidency Project, UC Santa Barbara; Congressional Record

## Overview

Joseph Robinette Biden Jr., a former senator from Delaware (1973–2009) and Vice President under Barack Obama (2009–2017), defeated incumbent Donald Trump in the 2020 election, winning 306 electoral votes and 81.3 million popular votes — the most votes ever cast for a presidential candidate. At 78, he became the oldest person ever inaugurated as president.

Biden announced in July 2024 that he would not seek re-election, endorsing Vice President Kamala Harris, who lost to Donald Trump in November 2024.

## COVID-19 Response

Biden signed the American Rescue Plan Act (March 11, 2021) — a $1.9 trillion COVID relief package including direct payments of $1,400 per person, extended unemployment benefits, and funds for vaccine distribution and state and local governments.

The vaccine rollout accelerated significantly in early 2021; by July 2021, approximately 70% of American adults had received at least one dose.

Source: Congressional Budget Office; Centers for Disease Control; American Presidency Project.

## Infrastructure and Climate

- Infrastructure Investment and Jobs Act (signed November 15, 2021) — $1.2 trillion for roads, bridges, broadband, and water systems; the largest federal infrastructure investment since the Interstate Highway System
- Inflation Reduction Act (signed August 16, 2022) — approximately $369 billion for climate and clean energy investments, the largest climate legislation in U.S. history; also authorized Medicare to negotiate drug prices
- CHIPS and Science Act (signed August 9, 2022) — $52 billion in subsidies to boost domestic semiconductor manufacturing

Source: Congressional Record; Congressional Budget Office; American Presidency Project.

## Foreign Policy

**Ukraine**: Russia invaded Ukraine on February 24, 2022. Biden mobilized Western support for Ukraine, coordinating substantial military and economic aid through NATO and other allies. The U.S. provided over $75 billion in aid to Ukraine by end of 2024.

**Afghanistan withdrawal**: The U.S. completed its withdrawal from Afghanistan on August 30, 2021, ending America's longest war. The Taliban retook control within weeks. The chaotic evacuation was widely criticized.

**Indo-Pacific strategy**: Biden formed AUKUS (Australia, UK, U.S. security pact) and strengthened the Quad (U.S., Australia, India, Japan).

Source: Miller Center, "Joe Biden: Foreign Affairs"; Department of State records; Congressional Research Service.

## Student Debt and Economic Actions

Biden attempted broad student loan cancellation (up to $10,000–20,000 per borrower); the Supreme Court struck down the program in Biden v. Nebraska (2023) as exceeding executive authority. Narrower targeted cancellations proceeded through existing regulatory authority.

Source: Biden v. Nebraska, 600 U.S. 477 (2023); Department of Education.
""",
    },
    {
        "slug": "47-trump",
        "name": "Donald J. Trump — Second Term (2025–present)",
        "content": """# Donald J. Trump — 47th President (Second Term)

Source: American Presidency Project, UC Santa Barbara; Federal Register; Congressional Record

## Overview

Donald Trump won the 2024 presidential election, defeating Democratic nominee Vice President Kamala Harris. He carried 312 electoral votes. Trump became only the second president in U.S. history to win non-consecutive terms (the first was Grover Cleveland in 1892).

Trump was inaugurated January 20, 2025.

## Executive Actions (First 100 Days)

Trump signed an unprecedented volume of executive orders in the opening weeks of his second term.

**Immigration**:
- Declared a national emergency at the southern border
- Invoked the Alien Enemies Act of 1798 to expedite deportations
- Ended birthright citizenship for children of undocumented immigrants (subject to legal challenges)
- Signed order to detain migrants and resume construction of border barriers

**Federal Workforce**:
- Established the Department of Government Efficiency (DOGE), led by Elon Musk, to reduce federal spending
- Ordered significant reductions in the federal workforce through buyouts and reductions-in-force

**Regulatory Action**:
- Withdrew the United States from the Paris Climate Agreement (second withdrawal)
- Reversed numerous Biden-era environmental regulations
- Declared a national energy emergency to accelerate fossil fuel production

Source: Federal Register, January–April 2025; American Presidency Project, executive orders and proclamations database.

## Tariff Policy

In early 2025, Trump imposed broad tariffs across trading partners:
- 25% tariffs on imports from Canada and Mexico
- Additional tariffs on Chinese goods, with rates escalating in rounds of retaliation
- "Liberation Day" tariffs (April 2025) — a sweeping set of tariffs on nearly all U.S. trading partners, calculated based on bilateral trade deficits

Source: Federal Register; Office of the United States Trade Representative; American Presidency Project.

## Note on Sources

This entry covers the early period of Trump's second term. Authoritative historical assessment of this presidency will develop over time as primary documents are processed by the National Archives and Presidential Library system. Information here is drawn from contemporaneous federal government records and the American Presidency Project, consistent with the citable-sources-only research policy.
""",
    },
]


def write_files(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for p in PRESIDENTS:
        path = out_dir / f"{p['slug']}.md"
        path.write_text(p["content"], encoding="utf-8")
        print(f"  wrote {path.name}")
    print(f"\nSeeded {len(PRESIDENTS)} president files -> {out_dir}")


if __name__ == "__main__":
    repo_root = Path(__file__).parent.parent.parent.parent
    out_dir = repo_root / "tools" / "doc" / "knowledge_base" / "us_presidents" / "markdown"
    write_files(out_dir)
