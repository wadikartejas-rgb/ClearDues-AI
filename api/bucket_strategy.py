import argparse, json
def plan(dpd, amount, currency, region):
 if dpd <= 30: bucket, tone, action = 'B1 (0-30 DPD Early Reminder)', 'Soft and Helpful', 'Send friendly payment link and check auto-debit failure'
 elif dpd <= 60: bucket, tone, action = 'B2 (31-60 DPD Mid-Delinquency)', 'Consultative and Structured', 'Offer partial payment or 7-day PTP (Promise-to-Pay) lock'
 elif dpd <= 90: bucket, tone, action = 'B3 (61-90 DPD Pre-NPA Critical)', 'Firm and Solution-Oriented', 'Escalate to Senior Specialist and offer restructuring review'
 else: bucket, tone, action = 'NPA (90+ DPD Recovery Stage)', 'Formal Legal and Settlement Notice', 'Issue compliant formal notice and one-time settlement (OTS) option'
 return {'region':region.upper(),'dpd':dpd,'overdue_amount':f'{currency} {amount}','bucket':bucket,'recommended_tone':tone,'next_best_action':action,'ptp_script':f'We value our relationship and want to prevent further credit impact on your {currency} {amount} balance. Can we lock a manageable payment date this week?'}
if __name__=='__main__':
 ap = argparse.ArgumentParser(); ap.add_argument('--dpd',type=int,required=True); ap.add_argument('--amount',type=float,required=True); ap.add_argument('--currency',default='USD'); ap.add_argument('--region',default='USA_FDCPA'); a = ap.parse_args()
 print(json.dumps(plan(a.dpd, a.amount, a.currency, a.region), indent=2))
