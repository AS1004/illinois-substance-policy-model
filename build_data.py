import pandas as pd
S={
"NHTSA24":("NHTSA, State Alcohol-Impaired-Driving Estimates: 2024 Data (DOT HS 813 813)","https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813813"),
"NHTSA23":("NHTSA, Alcohol-Impaired Driving: 2023 Data (DOT HS 813 713)","https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813713"),
"NHTSA23S":("NHTSA, Summary of Motor Vehicle Traffic Crashes: 2023 Data (DOT HS 813 762)","https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813762"),
"NHTSA22":("NHTSA, Alcohol-Impaired Driving: 2022 Data (DOT HS 813 578)","https://crashstats.nhtsa.dot.gov/api/public/viewpublication/813578"),
"NHTSA20":("NHTSA, Alcohol-Impaired Driving: 2020 Data (DOT HS 813 294)","https://crashstats.nhtsa.dot.gov/Api/Public/Publication/813294"),
"TVB":("TVB Project Roadblock, Fatalities by State (reprints NHTSA 2023 state table)","https://www.tvb.org/projectroadblock/fatalities-by-state/"),
"NHTSAUT":("NHTSA press release on Utah's .05% law (2022)","https://www.nhtsa.gov/press-releases/utah-lower-impaired-driving-law-study"),
"UTDPS":("Utah Department of Public Safety, Report on Utah's 0.05 BAC Law (June 2024)","https://wtsc.wa.gov/wp-content/uploads/2024/08/JUNE-2024-Report-on-Utahs-0.05-BAC-Law.docx.pdf"),
"IIHS":("Tippetts & Eichelberger, Extended evaluation of Utah's 0.05% BAC per se law, IIHS preprint, October 2026","https://www.iihs.org/research-areas/bibliography/ref/2382"),
"NHTSACOST":("NHTSA, Economic and Societal Impact of Motor Vehicle Crashes, 2019: press release (2023)","https://www.nhtsa.gov/press-releases/traffic-crashes-cost-america-billions-2019"),
"NHTSADD":("NHTSA, Drunk Driving overview page","https://nhtsa.gov/DrunkDriving"),
"VSL":("U.S. DOT, Departmental Guidance on Valuation of a Statistical Life","https://www.transportation.gov/office-policy/transportation-policy/revised-departmental-guidance-on-valuation-of-a-statistical-life-in-economic-analysis"),
"NSC":("National Safety Council, Costs of Motor-Vehicle Injuries, 2024","https://injuryfacts.nsc.org/all-injuries/costs/guide-to-calculating-costs/data-details/"),
"SOS":("Illinois Secretary of State, 2024 Illinois DUI Fact Book","https://prevention.org/Resources/f2d31f34-bf96-43e4-a435-2298cdf232c9/Illinois_DUI_Fact_Book.pdf"),
"HB4333":("Illinois General Assembly, HB4333 bill status, 104th G.A.","https://ilga.gov/ftp/legislation/104/BillStatus/HTML/10400HB4333.html"),
"SB3160":("Illinois General Assembly, SB3160 Kratom Prohibition Act bill status, 104th G.A.","https://ilga.gov/Legislation/BillStatus?GAID=18&DocNum=3160&DocTypeID=SB&LegId=165803&SessionID=114"),
"HB5242":("Illinois General Assembly, HB5242 Kratom Consumer Protection Act bill status, 104th G.A.","https://www.ilga.gov/Legislation/BillStatus?DocNum=5242&GAID=18&DocTypeID=HB&LegId=166936&SessionID=114"),
"MMWR":("Towers et al., Increases in Kratom-Related Reports to Poison Centers, 2015-2025, CDC MMWR 75(11), 2026","https://www.cdc.gov/mmwr/volumes/75/wr/mm7511a1.htm"),
"MMWRS":("Towers et al., Supplementary Table 2 (annual counts summed from reason-for-exposure rows)","https://stacks.cdc.gov/view/cdc/253287/cdc_253287_DS3.pdf"),
"CDCK":("CDC, Kratom and Related Products Situation Summary","https://www.cdc.gov/overdose-prevention/situation-summary/kratom.html"),
"FARS":("NHTSA, Fatality Analysis Reporting System (FARS), national CSV files, 2007-2024: accident and driver BAC (MIDRVACC) files","https://www.nhtsa.gov/file-downloads?p=nhtsa/downloads/FARS/"),
"PANEL":("NHTSA, State Alcohol-Impaired-Driving Estimates, nine annual reports covering 2007-2024 (DOT HS 812 483, 812 724, 812 917, 813 106, 813 301, 813 472, 813 579, 813 726, 813 813)","https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813813"),
"SPAC":("Illinois Governor's Office of Management and Budget, Budgeting for Results Technical Appendix, marginal criminal justice costs","https://budget.illinois.gov/content/dam/soi/en/web/budget/results-first-reports/adult-crime-and-juvenile-justice-domains-technical-appendix.pdf"),
"NBER":("Cotti et al., The Effects of E-Cigarette Taxes on E-Cigarette Prices and Tobacco Product Sales, NBER Working Paper 26724","https://www.nber.org/papers/w26724.pdf"),
"ECIG":("Cotti et al., journal version of the same study, 2022 (abstract)","https://pubmed.ncbi.nlm.nih.gov/36103752/"),
"ARTS":("U.S. Census Bureau, Annual Retail Trade Survey 2022, gross margin by store type, as reprinted by AIMS360","https://www.aims360.com/guides/how-to-get-your-product-in-stores"),
"NSDUH":("SAMHSA, 2019 National Survey on Drug Use and Health, Table 1.123B, kratom use by region","https://www.samhsa.gov/data/sites/default/files/reports/rpt29394/NSDUHDetailedTabs2019/NSDUHDetTabs1-123pe2019.pdf"),
"COMST":("Earth.com summary of Comstock et al., Addiction, 2026, kratom poison-center reports by state policy","https://www.earth.com/plants/surge-in-u-s-poison-center-calls-linked-to-natural-product/"),
"CPI":("U.S. Bureau of Labor Statistics, Consumer Price Index, annual averages (2017: 245.120; 2024: 313.689)","https://www.bls.gov/cpi/"),
"CDCMAP":("CDC, Kratom and Related Products Situation Summary, including the Figure 1 data table by state, 2025","https://www.cdc.gov/overdose-prevention/situation-summary/kratom.html"),
"BAN25":("Unanswered.io, Which states is kratom illegal in 2025? (secondary source)","https://unanswered.io/guide/states-kratom-illegal"),
"IDPH":("Tazewell County Health Department, 2023 Mortality Report, Appendix A (reprints Illinois Department of Public Health kratom deaths, 2018-2023)","https://tazewellhealth.org/DocumentCenter/View/2515/2023-Mortality-Report-Tazewell-County?bidId="),
"FOX":("FOX Chicago via AOL, As kratom use surges, Illinois debates how to regulate the product (May 2026)","https://www.aol.com/news/kratom-surges-illinois-debates-regulate-225007004.html"),
"RITA":("Rita-Venugopal, Association Between State Kratom Policy Status and Kratom-Involved Overdose Deaths, 2020-2024, Substance Use & Misuse 61(13), 2026 (abstract)","https://pubmed.ncbi.nlm.nih.gov/42132298/"),
"KOL":("Commentary on Comstock et al.: Here we go again, 2026","https://pmc.ncbi.nlm.nih.gov/articles/PMC13486914/"),
"TFP":("Chattanooga Times Free Press, Countdown to Tennessee's kratom ban (June 2026)","https://www.timesfreepress.com/news/2026/jun/29/countdown-to-tennessees-kratom-ban-chattanooga/"),
"TN1649":("Tennessee Fiscal Review Committee, Fiscal Note SB1656/HB1649 (January 2026)","https://www.capitol.tn.gov//Bills/114/Fiscal/SB1656.PDF"),
"TN1647":("Tennessee Fiscal Review Committee, Fiscal Note SB1655/HB1647 (January 2026)","https://www.capitol.tn.gov/Bills/114/Fiscal/SB1655.pdf"),
"NC468":("North Carolina Fiscal Research Division, Fiscal Note HB468 v3 (June 2025)","https://library.ncleg.gov/Sessions/2025/FiscalNotes/House/PDF/HFN468v3.pdf"),
"CO072":("Colorado Legislative Council Staff, Fiscal Note SB25-072, revised (April 2025)","https://content.leg.colorado.gov/sites/default/files/documents/2025A/bills/fn/2025a_sb072_r1.pdf"),
"UT45":("Utah Legislature, Fiscal Note S.B. 45 (2026)","https://pf.utleg.gov/public-web/sessions/2026GS/fiscal-notes/SB0045.fn.pdf"),
"STATES":("All In Solutions, Kratom & 7-OH Laws by State (December 2026; secondary source)","https://www.allinsolutions.com/is-kratom-legal-by-state/"),
"LOCAL":("Whole Earth Gifts, Is Kratom Legal in Illinois? (2026; vendor site, secondary source)","https://www.wholeearthgifts.com/kratom-guide/kratom-legality/is-kratom-legal-in-illinois/"),
"RHB":("Rehab Seekers, Is Kratom Legal in Illinois? (2026; secondary source)","https://rehabseekers.com/resources/kratom-7oh-ban-illinois/"),
"CENSUS":("U.S. Census Bureau, Vintage 2024 population estimates","https://files.hawaii.gov/dbedt/census/popestimate/2024/state-pop/NST-EST2024-POP.pdf"),
"ILTAX":("Illinois Department of Revenue, Retailers' occupation and use tax rates (6.25% on general merchandise)","https://tax.illinois.gov/questionsandanswers/139.html"),
}
pd.DataFrame([(k,*v) for k,v in S.items()],columns=["source_id","title","url"]).to_csv("data/sources.csv",index=False)
P=[];p=lambda *a:P.append(a)
p("BAC","Illinois","Per se limit in force","0.08 g/dL","2026","HB4333")
p("BAC","Illinois","HB4333: lower limit to 0.05","Re-referred to House Rules","2026-03-27","HB4333")
p("BAC","Utah","0.05 per se law takes effect (only state)","In force","2018-12-30","IIHS")
p("Kratom","Illinois","Kratom Control Act: sale to under-18s prohibited","In force","2015-01-01","RHB")
p("Kratom","Illinois","SB3160: ban purchase, possession, sale, distribution; Class B misdemeanor","Re-referred to Senate Assignments","2026-05-22","SB3160")
p("Kratom","Illinois","HB5242: registration, testing, labeling, insurance (alternative to a ban)","Re-referred to House Rules","2026-03-27","HB5242")
for c,d in [("East Peoria","2025-10"),("Morton","2025-11"),("Pekin","2025-12"),("Peoria Heights","2026-02")]: p("Kratom",c+", IL","Local ban","In force",d,"RHB")
for c,d in [("Alton","2018-03-28"),("Casey","2026-01-19"),("Bloomington","2026-01-26")]: p("Kratom",c+", IL","Local ban","In force",d,"LOCAL")
for s,d,n in [("Alabama","before 2025","In force"),("Arkansas","before 2025","In force"),("Indiana","before 2025","In force"),("Vermont","before 2025","In force"),("Wisconsin","before 2025","In force"),("Louisiana","2025-08-01","In force"),("Connecticut","2026-03-25","In force"),("Kansas","2026-07-01","In force"),("Tennessee","2026-07-01","In force"),("Massachusetts","2026-08","Temporary")]: p("Kratom",s,"Statewide ban",n,d,"STATES")
pd.DataFrame(P,columns=["policy","geography","provision","status","date","source_id"]).to_csv("data/policy_dataset.csv",index=False)
E=[];e=lambda *a:E.append(a)
def f(y,g,m,v,u,t,s,d): e(y,g,m,v,u,t,s,d)
f(2022,"Illinois","sos_alcohol_related_deaths",292,"deaths","observed","SOS","Secretary of State definition; NOT comparable with FARS imputed series")
for y,v in [(2019,26),(2020,45),(2021,55),(2022,60),(2023,40)]: f(y,"Utah","alcohol_related_fatal_crashes",v,"crashes","observed","UTDPS","State definition; not comparable with FARS imputed series")
for y,v in [(2020,20131),(2021,21735),(2022,21203)]: f(y,"Illinois","dui_arrests",v,"arrests","observed","SOS","DUI arrests recorded by Secretary of State")
f(2022,"Illinois","dui_dispositions_reported",5995,"cases","observed","SOS","Only 28% of cases had a disposition reported")
f(2022,"Illinois","dui_convictions",2274,"cases","observed","SOS","Convictions among reported dispositions")
f(2022,"Illinois","dui_court_supervision",3495,"cases","observed","SOS","Court supervision among reported dispositions")
for b,n in [("under_05",(275,150,463,269)),("05_07",(488,387,320,516)),("08_plus",(4273,3604,3021,3740))]:
  for y,v in zip((2020,2021,2022,2023),n): f("SFY%d"%y,"Utah","dui_arrests_bac_"+b,v,"arrests","observed","UTDPS","Arrests with a reported BAC result only")
for y,v in zip((2019,2020,2021,2022,2023),(9995,10532,10619,10412,11246)): f("SFY%d"%y,"Utah","dui_arrests_total",v,"arrests","observed","UTDPS","All DUI arrests, state fiscal year")
f(2017,"Illinois","police_cost_per_arrest",1005,"USD","agency estimate","SPAC","2017 dollars, all crime types")
f(2017,"Illinois","court_cost_misdemeanor",267,"USD","agency estimate","SPAC","2017 dollars, lowest listed court and legal cost per arrest, read as misdemeanor")
f(2017,"Illinois","court_cost_low_felony",6484,"USD","agency estimate","SPAC","2017 dollars, next lowest listed cost, read as lowest felony tier")
for y,v in [(2017,245.120),(2024,313.689)]: f(y,"United States","cpi",v,"index","observed","CPI","CPI-U annual average")
for g,v in [("Midwest",.7),("South",.7)]: f(2019,g,"past_year_kratom_use",v,"percent","survey estimate","NSDUH","People aged 12 and older")
for g,v in [("grocery",28.0),("health_personal_care",32.9),("sporting_hobby",44.6)]: f(2022,"United States","gross_margin_"+g,v,"percent of sales","survey estimate","ARTS","Store-type average")
f("2010-2023","United States","severe_outcome_ratio_no_ban_vs_ban",3.19,"rate ratio","published estimate","COMST","Poison-center severe outcomes, unrestricted vs. ban states")
for m,v in [("insurance",6000),("legal",2000),("court",3600),("income_loss",4230),("rehab",300),("reinstatement",580),("baiid",1420)]: f(2024,"Illinois","dui_cost_"+m,v,"USD per conviction","agency estimate","SOS","Component of $18,130 average cost of a DUI conviction; fact-book edition year")
sg=[168,318,449,772,862,770,879,788,794,907,2229];mu=[90,178,247,440,493,512,606,520,605,616,1205]
for i,y in enumerate(range(2015,2026)):
  f(y,"United States","kratom_reports_single",sg[i],"reports","observed","MMWRS","Poison-center exposure reports, kratom only")
  f(y,"United States","kratom_reports_multiple",mu[i],"reports","observed","MMWRS","Poison-center exposure reports, kratom plus other substances")
f(2025,"United States","kratom_detected_deaths",1216,"deaths","observed","CDCK","Overdose deaths with kratom detected, 47 jurisdictions, SUDORS")
f(2025,"United States","kratom_involved_deaths",1011,"deaths","derived","CDCK","83.1% of 1,216: medical examiner or coroner listed kratom as causing or contributing")
f(2025,"United States","kratom_only_deaths",163,"deaths","derived","CDCK","13.4% of 1,216: kratom the only drug involved")
for y,v in zip(range(2018,2024),(34,52,64,72,46,49)): f(y,"Illinois","kratom_deaths_idph",v,"deaths","observed","IDPH","Deaths involving kratom, Illinois Department of Public Health vital records")
for y,v in zip(range(2018,2024),(3,0,0,2,0,6)): f(y,"Tazewell County, IL","kratom_deaths_idph",v,"deaths","observed","IDPH","Deaths involving kratom")
f("2020-2024","United States","irr_regulated_vs_banned",3.27,"rate ratio","published estimate","RITA","Kratom-detected overdose deaths; 95% CI 1.78-6.02")
f("2020-2024","United States","irr_no_policy_vs_banned",4.19,"rate ratio","published estimate","RITA","Kratom-detected overdose deaths; 95% CI 2.94-5.98")
f("2015-2025","United States","kratom_deaths_npds",233,"deaths","observed","MMWR","Deaths among poison-center kratom reports; kratom not necessarily the cause")
f("2015-2025","United States","kratom_deaths_npds_multiple",184,"deaths","observed","MMWR","Of the 233, reports with other substances")
f(2025,"United States","kratom_hospitalizations",1087,"cases","observed","MMWR","538 single-substance + 549 multiple-substance")
for y,v in [(2024,13.7),(2025,14.2)]: f(y,"United States","vsl",v*1e6,"USD","agency estimate","VSL","DOT value of a statistical life")
f(2024,"United States","economic_cost_per_traffic_death",2050000,"USD","agency estimate","NSC","Economic cost only, no quality-of-life value")
f(2019,"United States","alcohol_crash_economic_cost",68.9e9,"USD","agency estimate","NHTSADD","Annual economic cost of alcohol-involved crashes")
f("FY26-27","Tennessee","ban_lost_taxable_sales",18216046,"USD per year","fiscal-note estimate","TN1649","Taxable sales base used for local revenue loss")
f("FY26-27","Tennessee","ban_state_revenue_loss",1229002,"USD per year","fiscal-note estimate","TN1649","General Fund")
f("FY26-27","Tennessee","ban_local_revenue_loss",501522,"USD per year","fiscal-note estimate","TN1649","Local government")
f("FY26-27","Tennessee","ban_incarceration_lower_penalty_bill",34300,"USD per year","fiscal-note estimate","TN1649","HB1649 summary table")
f("FY26-27","Tennessee","ban_jail_cost_enacted",285000,"USD per year","fiscal-note estimate, as reported","TFP","HB1649 as passed")
f("FY26-27","Tennessee","ban_incarceration_felony_bill",8142200,"USD per year","fiscal-note estimate","TN1647","HB1647, knowing possession a Class D felony")
f("FY26-27","North Carolina","regulation_total_state_cost",3098429,"USD per year","fiscal-note estimate","NC468","Licensing model, first full year")
f("FY25-26","North Carolina","regulation_startup_cost",6278023,"USD","fiscal-note estimate","NC468","Licensing model, start-up year")
f("FY26-27","North Carolina","regulation_enforcement_staff",1814660,"USD per year","fiscal-note estimate","NC468","19 enforcement FTE")
f("FY26-27","North Carolina","regulation_license_revenue",8625000,"USD per year","fiscal-note estimate","NC468","Paid by businesses")
f("FY26-27","Colorado","regulation_total_state_cost",409606,"USD per year","fiscal-note estimate","CO072","Product registration model")
f("FY26-27","Utah","license_revenue_at_risk",338400,"USD per year","fiscal-note estimate","UT45","Kratom license revenue lost under S.B. 45")
for g,v in [("United States",340110988),("Illinois",12710158),("Tennessee",7227750),("North Carolina",11046024)]: f(2024,g,"population",v,"people","official estimate","CENSUS","Resident population, July 1 2024")
pd.DataFrame(E,columns=["period","geography","indicator","value","unit","evidence_type","source_id","definition"]).to_csv("data/economic_dataset.csv",index=False)
A=[];a=lambda *x:A.append(x)
a("bac","effect","Reduction in alcohol-involved deaths",0,.044,.088,"share","IIHS;FARS","High: published Utah estimate at face value. Low: no effect. Central: half, because the Utah test in this project finds no lasting drop in deaths")
a("bac","arrest_increase","Increase in DUI arrests",0,.098,.125,"share","UTDPS","Central: share of Utah arrests with a known BAC that fell at .05-.07, SFY2020-23. High: growth in all Utah DUI arrests, SFY2019-23")
a("bac","cost_share","Share of full conviction cost borne per arrest",.379,.574,.962,"share","SOS","Low: convictions only. Central: supervision at one-third cost (judgment). High: supervision at full cost")
a("bac","gov_per_arrest","Public processing cost per added arrest",1286,1628,9584,"USD","SPAC;CPI","2024 dollars. Low: police only. Central: police plus misdemeanor court. High: police plus lowest felony court cost")
a("kratom","sales_scale","Illinois lost sales relative to Tennessee per-capita estimate",.5,1,2,"multiple","NSDUH","Central: past-year kratom use is 0.7% in both the Midwest and South. The width of the range is judgment")
a("kratom","margin","Seller margin lost per dollar of sales",.28,.329,.446,"share","ARTS","Low: grocery stores. Central: health and personal care stores. High: sporting goods and hobby stores")
a("kratom","elasticity","Price elasticity of demand (absolute value)",.4,1,2.2,"ratio","NBER;ECIG","Low: cigarettes. High: e-cigarettes. Central: between the two (geometric mean is 0.94)")
a("kratom","enforcement","Illinois public enforcement cost",501180,2589230,16406290,"USD per year","TFP;TN1647;NC468","Low: jail cost of Tennessee's enacted ban. Central: plus NC enforcement staffing. High: TN felony bill plus NC staffing. All population-scaled")
a("kratom","il_deaths","Illinois kratom-attributable deaths per year",3.4,18.7,34,"deaths","CDCMAP;FOX","High: all 34 Illinois overdose deaths with kratom detected in 2025. Low: 10% of them (IDPH says over 90% involve other substances). Central: midpoint (judgment)")
a("kratom","effectiveness","Share of those deaths a ban prevents",0,.347,.694,"share","RITA","High: cross-state gap at face value (1 - 1/3.27). Low: no effect. Central: half, the same rule used for the BAC limit")
pd.DataFrame(A,columns=["policy","parameter","description","low","central","high","unit","source_id","basis"]).to_csv("data/assumptions.csv",index=False)
