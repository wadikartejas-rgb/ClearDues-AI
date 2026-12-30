import argparse, json
RULES = {
 'INDIA_RBI': {'hours':'08:00-19:00 IST','banned':['jail','police','arrest','shame','neighbor','family','seize immediately','blacklist permanently'],'law':'RBI Fair Practice Code'},
 'USA_FDCPA': {'hours':'08:00-21:00 Local','banned':['arrest','sheriff','garnish tomorrow','federal crime','lawsuit today','third party disclosure'],'law':'15 U.S.C. 1692 (FDCPA)'},
 'UK_FCA': {'hours':'08:00-21:00 UK','banned':['bailiff today','court order issued','harass','vulnerable ignore','mental health disregard'],'law':'FCA CONC 7'}
}
def audit(text, region):
 reg = RULES.get(region.upper(), RULES['INDIA_RBI'])
 low = text.lower()
 hits = [w for w in reg['banned'] if w in low]
 score = max(0, 100 - len(hits)*35)
 return {'region':region.upper(),'regulation':reg['law'],'allowed_contact_hours':reg['hours'],'compliance_score':score,'status':'PASS' if not hits else 'VIOLATION_BLOCKED','flagged_terms':hits,'recommendation':'Safe to send' if not hits else 'Rewrite using empathetic PTP-focused language'}
if __name__=='__main__':
 ap = argparse.ArgumentParser(); ap.add_argument('--text',required=True); ap.add_argument('--region',default='INDIA_RBI'); a = ap.parse_args()
 print(json.dumps(audit(a.text, a.region), indent=2))
