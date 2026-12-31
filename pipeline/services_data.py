from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent          # the repository folder
SRC = ROOT / "source_files"                           # put the official PDFs and the Top-100 XLS here (see pipeline/README.md)

"""Structured India-Oman CEPA services commitments (Annex 8A India, Annex 8B Oman).
market = whose market the commitment opens: 'india' = Omani suppliers in India (Annex 8A),
'oman' = Indian suppliers in Oman (Annex 8B). Modes: 1 cross-border, 2 consumption abroad,
3 commercial presence, 4 presence of natural persons. 'None' = no limitation (fully open);
'Unbound' = no commitment (country keeps full freedom to restrict).
"""
import json

H = "Unbound except as in the horizontal section (business visitors / intra-corporate transferees)"
OPEN = {"1": "None", "2": "None", "3": "None", "4": H}

def e(market, section, sector, cpc, own, ma, nt=None, cond=(), page=0, kw=""):
    return {"market": market, "section": section, "sector": sector, "cpc": cpc, "ownership": own,
            "ma": ma, "nt": nt or {"1": "None", "2": "None", "3": "None", "4": H}, "conditions": list(cond),
            "page": page, "keywords": kw}

I, O = "india", "oman"
S = []
# ---------------- INDIA (Annex 8A): Omani suppliers in India ----------------
S += [
 e(I,"Professional services","Accounting and book-keeping (excluding auditing)","CPC 862**","No commitment for setting up in India (Mode 3 unbound)",
   {"1":"None","2":"None","3":"Unbound","4":H},{"1":"None","2":"None","3":"Unbound","4":H+"; professional indemnity insurance from home country required"},
   ["Auditing is excluded.","Using the title 'Chartered Accountant' or 'Cost Accountant' needs registration with the Indian professional body under a reciprocity scheme."],7,"ca chartered accountant bookkeeping accounts cost accountant finance"),
 e(I,"Professional services","Architectural services","CPC 8671","Partnership firm of architects only",
   {"1":"None","2":"None","3":"None, but only as a partnership firm constituted by architects","4":"Only for a consultant/designer on a specific project with Central Government permission, or a registered 'Architect' under reciprocity"},
   None,["Use of the title 'Architect' requires registration with the Indian professional body under reciprocity."],8,"architect design building"),
 e(I,"Professional services","Engineering services","CPC 8672","No limit (100%)",OPEN,None,[],8,"engineer engineering consultancy design"),
 e(I,"Professional services","Integrated engineering services","CPC 8673","No limit (100%)",OPEN,None,[],8,"engineering epc turnkey"),
 e(I,"Professional services","Urban planning and landscape architecture","CPC 8674","Partnership firm of architects only",
   {"1":"None","2":"None","3":"None, but only as a partnership firm constituted by architects","4":"Only project consultants with Central Government permission, or registered architects under reciprocity"},None,["Use of the title 'Architect' requires registration under reciprocity."],9,"urban planning landscape"),
 e(I,"Professional services","Medical and dental services","CPC 9312","Allowed if latest treatment technology is brought in",
   {"1":"Only provider-to-provider between established medical institutions (second opinion, research)","2":"None","3":"Allowed on condition that the latest technology for treatment is brought in","4":"Only for charitable purposes, with permission of relevant authorities"},
   {"1":"Unbound except as in market access","2":"None","3":"Foreign-qualified professionals may practise medicine for charitable purposes, and dentistry for teaching and research, with permission","4":H},
   [],9,"doctor dentist medical clinic physician healthcare"),
 e(I,"Professional services","Veterinary services","CPC 932","No limit (100%)",OPEN,None,[],10,"vet veterinary animal"),
 e(I,"Professional services","Midwives, nurses, physiotherapists, paramedical","CPC 93191","Allowed if latest treatment technology is brought in",
   {"1":"Only provider-to-provider between established medical institutions","2":"None","3":"None, subject to bringing in the latest treatment technology","4":H},{"1":"Unbound except as in market access","2":"None","3":"None","4":H},[],10,"nurse nursing physiotherapy paramedic midwife"),
 e(I,"Computer services","Computer and related services","CPC 841-845, 849","No limit (100%)",OPEN,None,[],10,"it software computer data processing programming tech digital"),
 e(I,"Research and development","R&D in natural sciences and engineering/technology","CPC 85101, 85103","No limit (100%)",OPEN,None,["Excludes atomic energy and accessing Indian biological resources for R&D."],11,"research r&d science technology lab"),
 e(I,"Research and development","R&D in agricultural sciences","CPC 85104","No commitment for setting up in India",{"1":"None","2":"None","3":"Unbound","4":H},{"1":"None","2":"None","3":"Unbound","4":H},[],11,"agriculture research"),
 e(I,"Research and development","R&D in social sciences and humanities (excluding law)","CPC 852**","No limit (100%)",OPEN,None,[],12,"social science research economics"),
 e(I,"Research and development","Interdisciplinary R&D","CPC 853","No commitment for setting up in India",{"1":"None","2":"None","3":"Unbound","4":H},{"1":"None","2":"None","3":"Unbound","4":H},[],12,"research interdisciplinary"),
 e(I,"Real estate","Real estate consultancy (fee or contract basis only)","CPC 822**","No limit (100%)",OPEN,None,["Covers consultancy only, not real estate business."],12,"property real estate consultancy"),
 e(I,"Rental and leasing","Leasing of ships or aircraft without operators","CPC 83103, 83104","No limit (100%)",OPEN,{"1":"None","2":"None","3":"Minimum capitalisation norms apply","4":H},["Ship leasing excludes actual international transport of cargo."],12,"leasing ship aircraft rental"),
 e(I,"Rental and leasing","Leasing of other transport equipment, machinery, household goods","CPC 83101-83102, 83105-83109, 832","No limit for presence; cross-border not committed",
   {"1":"Unbound","2":"None","3":"None","4":H},{"1":"Unbound","2":"None","3":"Minimum capitalisation norms apply","4":H},[],12,"equipment rental machinery leasing"),
 e(I,"Other business services","Advertising services","CPC 87110, 87120","Allowed; management must be resident in India",
   {"1":"Foreign channels and print media must seek advertising through Indian entities","2":"None","3":"None except as in national treatment","4":H},
   {"1":"Majority of content to be created locally by Indian nationals","2":"None","3":"Persons controlling management must be resident in India","4":H},[],13,"advertising marketing media ads"),
 e(I,"Other business services","Management consulting (excluding legal)","CPC 865**, 86601","No limit (100%)",OPEN,None,[],14,"management consulting consultancy strategy business advisory"),
 e(I,"Other business services","Technical testing and analysis","CPC 8676","No limit (100%)",OPEN,None,[],14,"testing inspection lab certification"),
 e(I,"Other business services","Services incidental to fishing, mining, energy distribution consultancy","CPC 882, 883, 5115, 887**","Allowed, subject to state and local laws",
   {"1":"None","2":"None","3":"None, subject to state and local laws","4":H},None,["Energy distribution covers consultancy on electricity transmission and distribution only."],14,"mining oilfield fishing energy electricity power"),
 e(I,"Other business services","Placement and supply of personnel","CPC 872","No limit (100%)",OPEN,None,[],15,"recruitment manpower staffing hr placement"),
 e(I,"Other business services","Scientific and technical consulting (excluding map making)","CPC 8675**","No commitment for setting up in India",{"1":"None","2":"None","3":"Unbound","4":H},{"1":"None","2":"None","3":"Unbound","4":H},[],15,"surveying geology technical consulting"),
 e(I,"Other business services","Maintenance and repair of equipment, building cleaning, packaging, photography, convention, duplicating","CPC 633, 874, 875**, 876, 87909, 87904","No limit (100%)",OPEN,None,["Photography excludes aerial and satellite photography."],15,"repair maintenance cleaning packaging photography events conference"),
 e(I,"Other business services","Specialty design","CPC 87907**","Partnership firm of architects only",{"1":"None","2":"None","3":"Only as a partnership firm constituted by architects","4":"Project consultants with Central Government permission, or registered architects"},None,[],16,"interior design specialty design"),
 e(I,"Other business services","Translation and interpretation","CPC 87905","Commercial presence allowed; cross-border not committed",{"1":"Unbound","2":"Unbound","3":"None","4":H},{"1":"Unbound","2":"Unbound","3":"None","4":H},[],17,"translation interpreter language"),
 e(I,"Other business services","Call centres and telephone-based support","CPC 85931, 85939","No limit (100%)",OPEN,None,[],17,"call centre bpo telemarketing customer support"),
 e(I,"Telecommunications","Basic telecom: voice, mobile, data, leased circuits, internet","CPC 7521-7523**","Foreign investment up to 74% (government approval above 49%)",
   {"1":"Unbound","2":"None","3":"Indian company with licence; foreign investment up to 74%, approval needed above 49%; number of licences may be limited (min. two per area); no resale","4":H},
   {"1":"Unbound","2":"None","3":"Security and technical heads must be resident Indian citizens; majority of directors Indian; foreign CEO/CFO/MD and foreign technical staff need security clearance","4":H},["Excludes broadcasting."],18,"telecom mobile internet isp telephone network"),
 e(I,"Telecommunications","Value-added: e-mail, voice mail, online databases, EDI, data processing","CPC 7523, 843**","Foreign investment up to 74% (government approval above 49%)",
   {"1":"None, but only through commercial arrangements with licensed telecom providers","2":"None","3":"Indian licensed company; foreign investment up to 74%, approval above 49%","4":H},None,[],19,"email data online information edi"),
 e(I,"Audiovisual","Film and video production and distribution","CPC 96112, 96113","Allowed; film imports capped",
   {"1":"Unbound","2":"Unbound (technical feasibility)","3":"None, but import of titles limited to 100 per year","4":H},{"1":"Unbound","2":"Unbound","3":"None","4":H},[],19,"film movie video production cinema media"),
 e(I,"Audiovisual","Sound recording and post-production (editing, animation, VFX, subtitling)","CPC Ver.2 9611, 9613","No limit (100%)",OPEN,None,[],20,"animation vfx editing sound music post production"),
 e(I,"Construction","Construction and related engineering (buildings, civil, installation, finishing)","CPC 511-518","Allowed, subject to state/local laws",
   {"1":"None","2":"None","3":"None, except: farm house construction prohibited; petroleum-sector construction subject to economic needs test; state/local laws apply","4":H},
   {"1":"None","2":"None","3":"FDI policy and FEMA rules apply, incl. 3-year lock-in on repatriating each tranche of FDI (except hotels, resorts, hospitals, SEZs, educational institutions, old-age homes, NRI investment); land-use and building by-laws apply","4":H},[],21,"construction contractor building civil engineering infrastructure"),
 e(I,"Distribution","Commission agents and wholesale trade (excluding e-commerce, live animals)","CPC 621**, 622**","Allowed with RBI/Government approval",
   {"1":"None","2":"None","3":"None, subject to RBI/Government approval, FEMA and state/local laws","4":H},{"1":"None","2":"None","3":"As in market access","4":H},["Wholesale and agency excludes beverages, tobacco and live animals."],22,"wholesale trading distribution import export agent dealer"),
 e(I,"Distribution","Single-brand retail and its franchising","CPC (retail)","Foreign investment up to 51% (retail)",
   {"1":"Unbound","2":"Unbound","3":"Retail: up to 51% under FDI policy and FEMA; franchising subject to RBI approval","4":H},{"1":"Unbound","2":"Unbound","3":"Unbound","4":H},["Excludes petroleum products, natural gas, tobacco and liquor."],23,"retail shop store brand franchise"),
 e(I,"Education","Higher education","CPC 923","Allowed; fees can be fixed by the authority",
   {"1":"None, subject to approval for programmes leading to recognised degrees/diplomas","2":"None","3":"None, but fees may be fixed by an appropriate authority (no capitation fees or profiteering); state regulations apply","4":H},{"1":"None","2":"None","3":"Subject to relevant laws","4":H},[],25,"university college higher education degree campus"),
 e(I,"Environmental","Refuse disposal and sanitation","CPC 9402, 9403","No limit (100%)",OPEN,None,["Excludes services by public utilities and government."],25,"waste garbage sanitation environment"),
 e(I,"Financial services","Life, non-life insurance and reinsurance","GATS 5(a)(i)-(ii)","Foreign investment up to 49%",
   {"1":"Unbound (non-life: freight insurance can be bought abroad as per contract terms)","2":"Unbound","3":"Indian company with foreign investment up to 49%; minimum capital norms","4":H},{"1":"Unbound","2":"Unbound","3":"Unbound","4":H},["Reinsurance abroad only for risk left after obligatory placements with Indian insurers.","All subject to IRDAI rules."],26,"insurance life general reinsurance insurer"),
 e(I,"Financial services","Insurance auxiliary: consultancy, actuarial, risk assessment","GATS 5(a)(iv)","Foreign investment up to 51% (actuarial: partnerships)",
   {"1":"None","2":"Unbound","3":"Indian company with foreign investment up to 51%; actuarial services through partnerships approved by the Institute of Actuaries of India","4":H},
   {"1":"None except certification and residency for actuaries","2":"None","3":"Residency of key managers, repatriation and disclosure rules apply","4":H},["Reinsurance brokers must register with IRDAI; no representative offices for intermediaries."],28,"actuarial insurance broker risk"),
 e(I,"Financial services","Banking: deposits, lending, payments, guarantees, money market and forex trading","GATS 5(a)(v)-(x)","Foreign bank branch, wholly owned subsidiary, or up to 49% in a private bank",
   {"1":"Unbound","2":"Unbound","3":"Branch (GATS numerical limits), wholly owned subsidiary, or up to 49% in an Indian private bank; RBI approval, reciprocity and economic needs tests; licences may be refused above 15% foreign share of banking assets; securities broking JV up to 74%","4":H},
   {"1":"Unbound","2":"Unbound","3":"Public sector surplus funds only in banks incorporated in India","4":H},[],28,"bank banking loans deposits finance lending forex"),
 e(I,"Financial services","Factoring, venture capital, financial leasing, underwriting, asset management, financial advice","GATS 5(a)(vii), (xi), (xiii), (xvi)","Through a company incorporated in India",
   {"1":"Unbound","2":"Unbound","3":"Incorporation in India; minimum capital and RBI/SEBI rules; venture capital only for SEBI-registered foreign VC investors","4":H},{"1":"Unbound","2":"Unbound","3":"As in market access","4":H},[],31,"asset management fund venture capital leasing advisory investment"),
 e(I,"Financial services","Financial information and data processing","GATS 5(a)(xv)","Allowed; data laws apply",
   {"1":"None, subject to Indian data laws (transfer, storage, processing)","2":"Same","3":"Same","4":H},None,[],33,"fintech data financial information"),
 e(I,"Financial services","Payment systems (QR merchant payments, instant transfers)","GATS 5(a)(xvii)","Cross-border link on reciprocal basis",
   {"1":"Reciprocal access to each other's payment infrastructure for QR merchant payments and instant fund transfers","2":"Unbound","3":"Unbound","4":"Unbound"},{"1":"Unbound","2":"Unbound","3":"Unbound","4":"Unbound"},["Basis for UPI-type linkages between the two countries."],33,"payments upi qr remittance transfer fintech"),
 e(I,"Health","Hospital services","CPC 9311","Allowed if latest treatment technology is brought in",
   {"1":"Only provider-to-provider between established medical institutions","2":"None","3":"None, provided the latest treatment technology is brought in","4":"Horizontal section; none for charitable purposes"},None,[],34,"hospital healthcare medical"),
 e(I,"Tourism","Hotels, lodging, travel agencies and tour operators","CPC 641-643, 7471","No limit (100%)",OPEN,None,[],34,"hotel tourism travel agency tour"),
 e(I,"Tourism","Tourist guides","CPC 7472","Ceiling of 500 guides",{"1":"Unbound","2":"None","3":"Numerical ceiling of 500 tourist guides","4":"Ceiling of 500 guides; others as horizontal section"},{"1":"Unbound","2":"None","3":"None","4":H},[],34,"tour guide"),
 e(I,"Recreation","Entertainment, libraries and archives, sporting services","CPC 9619**, 96311, 96312**, 964**","No limit (100%)",
   {"1":"Entertainment: unbound; others none","2":"None","3":"None","4":H+"; sporting subject to reciprocity"},None,["Sporting excludes lottery, gambling and betting."],35,"entertainment sports events theatre library"),
 e(I,"Transport","International maritime transport (freight and passengers)","Maritime","Indian-flag operation needs an Indian company",
   {"1":"None, but preference to Indian-flag vessels for government cargo; LNG unbound; passengers on reciprocity","2":"None","3":"Indian-registered company to operate an Indian-flag ship; other forms unbound","4":"Unbound for crews and key shore personnel"},None,["Cabotage (India coastal shipping) is excluded."],35,"shipping maritime freight vessel"),
 e(I,"Transport","Maritime auxiliary: cargo handling, storage, container depots, agency, freight forwarding, ship repair, ship broking","Maritime auxiliary","Through a company registered in India",
   {"1":"Cargo handling, storage, depots: unbound; agency, forwarding, repair: none","2":"None","3":"None, through a company registered in India with principal place of business in India","4":H},None,["Customs clearance: commercial presence unbound."],37,"logistics freight forwarding port cargo warehouse customs clearing shipping agency"),
 e(I,"Transport","Aircraft repair and maintenance","Air transport","No limit (100%)",OPEN,None,["Excludes line maintenance."],39,"aircraft mro aviation maintenance"),
]
# ---------------- OMAN (Annex 8B): Indian suppliers in Oman ----------------
S += [
 e(O,"Professional services","Legal services (home, third-country and international law consulting only)","Part of CPC 861","Foreign equity up to 70%",{"1":"None","2":"None","3":"Foreign equity up to 70%","4":H},None,["Omani law practice not covered."],7,"lawyer legal law firm advocate"),
 e(O,"Professional services","Accounting, auditing and book-keeping","CPC 8621, 8622","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Professionals in this sector qualify for 180-day stays (horizontal section)."],7,"ca chartered accountant audit auditing bookkeeping accounts"),
 e(O,"Professional services","Taxation services","CPC 8630","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Professionals qualify for 180-day stays."],7,"tax vat taxation advisory"),
 e(O,"Professional services","Architecture, engineering, integrated engineering, urban planning","CPC 8671-8674","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Professionals qualify for 180-day stays."],7,"architect engineer engineering design urban planning"),
 e(O,"Professional services","Medical, dental, veterinary, nurses, midwives, physiotherapists","CPC 9312, 93201, 93191","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Professionals qualify for 180-day stays."],7,"doctor dentist nurse vet medical clinic physiotherapy healthcare"),
 e(O,"Computer services","Computer and related services","CPC 841-845, 849","Foreign equity up to 100% (wholly foreign-owned subsidiary allowed)",{"1":"None","2":"None","3":"Foreign equity up to 100%; wholly foreign-owned subsidiaries permitted","4":H},None,["Professionals qualify for 180-day stays."],8,"it software computer data processing programming tech digital"),
 e(O,"Research and development","Research and development services","CPC 851-853","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],8,"research r&d science lab"),
 e(O,"Real estate","Real estate involving own or leased property","CPC 821","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Real estate brokerage only by Omani nationals and Omani-owned enterprises.","Foreigners may own real estate only in designated tourist areas; 50-year renewable leases for business premises (horizontal)."],8,"property real estate developer broker"),
 e(O,"Rental and leasing","Leasing without operators: ships, aircraft, transport equipment, machinery","CPC 831-832","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],9,"equipment rental leasing machinery"),
 e(O,"Other business services","Advertising, market research, management consulting and related services","CPC 871, 86401, 865, 866","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Management consulting professionals qualify for 180-day stays (excluding legal consultancy)."],9,"advertising marketing market research management consulting consultancy strategy"),
 e(O,"Other business services","Technical testing; services incidental to agriculture, fishing, mining incl. oilfield drilling, manufacturing, energy distribution","CPC 8675, 8676, 881, 882, 883, 5115, 884, 885, 887","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],10,"oilfield drilling mining testing inspection energy manufacturing agriculture fishing"),
 e(O,"Other business services","Maintenance and repair of equipment, building cleaning, packaging, convention, specialty design","CPC 633, 8861-8866, 874, 876, 87909, 87907","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Repair excludes ships, aircraft and other transport equipment."],10,"repair maintenance cleaning packaging events conference interior design"),
 e(O,"Other business services","Mailing lists, trade fairs and exhibitions, call centres","CPC 1.1 8595, 8597, 85931, 85939","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],11,"exhibition trade fair call centre bpo telemarketing"),
 e(O,"Communication","Courier services","CPC 7512","Foreign equity up to 100% (wholly foreign-owned allowed)",{"1":"None","2":"None","3":"Foreign equity up to 100%; wholly foreign-owned subsidiaries permitted","4":H},None,[],12,"courier parcel express delivery"),
 e(O,"Telecommunications","Telecom: voice, mobile, data, internet, leased circuits, value-added","Basic and value-added telecom","Foreign equity up to 70%",{"1":"None","2":"None","3":"Foreign equity up to 70% (schedule also mentions wholly foreign-owned subsidiaries)","4":H},None,["Scheduled under GATS basic telecom notes; spectrum availability may limit licences."],12,"telecom mobile internet isp telephone network data"),
 e(O,"Audiovisual","Film distribution, sound recording, cinemas, post-production","CPC 9611, 9612, Ver.2 9613","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],15,"film movie cinema media animation music"),
 e(O,"Construction","Construction and related engineering","CPC 511-518","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Construction professionals qualify for 180-day stays."],15,"construction contractor building civil engineering infrastructure"),
 e(O,"Distribution","Commission agents, wholesale, retail and franchising","CPC 621, 622, 631-632, 6111, 6113, 6121, 8929","Foreign equity up to 70%",{"1":"None","2":"None","3":"Foreign equity up to 70%","4":H},None,[],16,"retail wholesale trading distribution shop store franchise agent dealer"),
 e(O,"Education","Primary, secondary, higher, adult and other education","CPC 921-924, 929","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Education professionals qualify for 180-day stays."],16,"school university college education training teacher"),
 e(O,"Environmental","Sewage, refuse, sanitation, exhaust cleaning, noise, nature protection","CPC 9401-9409","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],17,"waste sewage environment sanitation"),
 e(O,"Financial services","Insurance (life, non-life, reinsurance), intermediation and auxiliary","CPC 812, 8140","Foreign equity up to 100% (subsidiaries and branches)",{"1":"None","2":"None","3":"Foreign equity up to 100%; wholly foreign-owned subsidiaries and branches permitted","4":H},None,[],17,"insurance insurer broker reinsurance actuarial"),
 e(O,"Financial services","Banking and other financial services","CPC 811-813","Foreign equity up to 70%",
   {"1":"None for financial information and advisory; unbound for other services","2":"None","3":"Foreign equity up to 70%; subsidiaries and branches permitted; single holding in a local bank capped at 35%; max four branches in Muscat per bank","4":H},{"1":"None for information and advisory; unbound for others","2":"None","3":"None","4":H},[],18,"bank banking loans finance asset management brokerage forex payments"),
 e(O,"Health","Hospital services","CPC 9311","Foreign equity up to 100% only for hospitals over 50 beds",{"1":"None","2":"None","3":"Foreign equity up to 100% only for hospitals of more than 50 beds","4":H},None,[],21,"hospital healthcare medical"),
 e(O,"Health","Other human health and social services","CPC 9319, 933","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Not allowed: specialised rehabilitation centres, elderly homes, orphanages."],21,"health clinic diagnostic social services"),
 e(O,"Tourism","Hotels, restaurants, travel agencies and tour operators","CPC 641-642, 7471","Hotels and travel agencies 100%; restaurants 70%",{"1":"None","2":"None","3":"Foreign equity up to 100%; restaurants up to 70%","4":H},None,[],22,"hotel restaurant tourism travel agency tour cafe"),
 e(O,"Recreation","Entertainment, libraries, museums, sporting services","CPC 9619, 963, 964","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],22,"entertainment sports events museum theatre"),
 e(O,"Transport","Maritime transport: passengers, freight, supporting services, vessel repair","CPC 7211, 7212, 745, 8868","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["Port services (pilotage, towing, fuel, berths, repairs) available on non-discriminatory terms."],23,"shipping maritime freight vessel port"),
 e(O,"Transport","Aircraft repair, sale of air transport, computer reservation systems","CPC 8868, GATS air annex","Foreign equity up to 70%",{"1":"None","2":"None","3":"Foreign equity up to 70%","4":H},None,[],24,"aviation aircraft mro airline ticketing"),
 e(O,"Transport","Road transport: passengers, freight, truck rental with driver, repair","CPC 7121-7124, 6112, 8867, 744","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,[],24,"trucking road transport bus logistics haulage"),
 e(O,"Transport","Cargo handling, storage and warehousing, freight agency","CPC 741-749","Foreign equity up to 70%",{"1":"None","2":"None","3":"Foreign equity up to 70%","4":H},None,[],25,"logistics freight forwarding warehouse storage cargo"),
 e(O,"Other services","Indian traditional medicine (including yoga)","Not elsewhere included","Foreign equity up to 100%",{"1":"None","2":"None","3":"Foreign equity up to 100%","4":H},None,["A commitment rarely seen in any country's schedule."],25,"ayurveda yoga traditional medicine wellness unani siddha homeopathy"),
]
MOBILITY = {
 "india": {"title": "Omani people entering India (Annex 8A, horizontal section)", "page": 5, "categories": [
   {"name": "Business visitors", "stay": "90 days per visit", "who": "Negotiating service contracts or sale of goods (no direct sales to the public), investors or their managers/specialists setting up an investment, and their advisers. Must show nationality and receive no pay from an Indian source.", "where": "All committed sectors"},
   {"name": "Intra-corporate transferees", "stay": "2 years or contract period, whichever is less", "who": "Managers, executives and specialists transferred to a branch, subsidiary or affiliate in India.", "where": "Sectors where Mode 3 (commercial presence) is committed"}],
   "notes": ["No contractual service supplier or independent professional category in India's schedule.", "Accounting professionals also need professional indemnity insurance from the home country.", "Architects and doctors have sector-specific limits (see the sector)."]},
 "oman": {"title": "Indian people entering Oman (Annex 8B, horizontal section)", "page": 2, "categories": [
   {"name": "Business visitors", "stay": "90 days", "who": "People not based in Oman visiting for business negotiations or preparatory work to set up a business (no direct sales).", "where": "All committed sectors"},
   {"name": "Intra-corporate transferees (managers, executives, specialists)", "stay": "2 years, renewable for 2 more (max 4 years)", "who": "Employees of the company's Oman presence; limited to 50% of its personnel, subject to Oman labour laws.", "where": "All committed sectors"},
   {"name": "Contractual service suppliers", "stay": "Up to 2 years, renewable for 2 more (max 4 years)", "who": "Employees of an Indian company with no presence in Oman that has a services contract with a business in Oman, supplying the service as professionals.", "where": "All committed sectors"},
   {"name": "Professionals", "stay": "180 days", "who": "Accounting, auditing, book-keeping; taxation; architecture; engineering; urban planning; medical, dental, veterinary, nursing and paramedical; computer services; R&D; management consulting; construction; education.", "where": "The listed sectors only"}],
   "notes": ["Representative offices are allowed in all sectors.", "Foreigners may own real estate only in designated tourist areas; service suppliers get 50-year renewable leases."]},
 "procedure": ["Each country must publish its visa and work-permit categories, documents and procedures, and keep them up to date (Annex 8C, Art. 2).",
   "Applications, including renewals, must be processed expeditiously; applicants are told of missing information and of the outcome without undue delay (Art. 3).",
   "Processing fees must be reasonable and must not unduly delay trade in services (Art. 3.5)."]}
HORIZONTAL = {
 "india": ["Commercial presence normally means incorporating a company in India (joint venture or wholly owned subsidiary); liaison, branch or project offices allowed under FEMA.",
           "India's Consolidated FDI Policy 2020 and FEMA rules apply, but cannot be changed so as to cancel a CEPA commitment; sector caps in the schedule prevail.",
           "Public services (social security, public education, health, utilities, public transport) are not covered.",
           "Subsidies may be limited to Indian suppliers; national-security measures are reserved."],
 "oman": ["Representative offices are allowed in every committed sector.",
          "Foreign ownership caps are listed per sector (most are 100%; 70% for legal, telecom, distribution, banking, restaurants, aviation services and cargo handling).",
          "Income tax rate is the same for all business types (petroleum income taxed higher).",
          "Foreigners may own real estate only in designated tourist areas; 50-year renewable leases for business premises."]}
if __name__ == "__main__":
    for i, s in enumerate(S): s["id"] = i
    json.dump({"sectors": S, "mobility": MOBILITY, "horizontal": HORIZONTAL}, open(ROOT / "data" / "services.json", "w"), indent=0, ensure_ascii=False)
    print(len(S), "sectors:", sum(s["market"] == "india" for s in S), "India,", sum(s["market"] == "oman" for s in S), "Oman")
