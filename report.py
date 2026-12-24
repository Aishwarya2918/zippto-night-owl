"""Builds outputs/report.pdf (page 1 = CFO memo)."""
import pandas as pd
from reportlab.platypus import *
from reportlab.lib.styles import getSampleStyleSheet
S=getSampleStyleSheet()
def P(t,s='BodyText'): return Paragraph(t,S[s])
def bullets(xs): return [P('• '+x) for x in xs]
def pre(path):
    t=open(path).read().replace('```sql\n','').replace('```\n','').replace('```','')
    return Preformatted(t,S['Code'].clone('c',fontSize=6.3,leading=7.5,leftIndent=0),maxLineLength=118)
memo=[P('CFO memo: night delivery (00:00-04:00)','Title'),
 P('<b>Decision.</b> Do not keep nights as they run today. (1) End free night delivery and charge everyone Rs 25. (2) Keep Bengaluru and Mumbai open. (3) In Gurugram and Hyderabad, trial 2 night stores instead of 4 for 6 weeks, and close nights there if margin stays negative.'),
 P('Evidence','Heading2'),*bullets([
 'Night loses Rs 21.52 per order (day earns Rs 97.17): Rs 6.3 lakh lost in 8 weeks, about Rs 7.1 lakh if refunds are also charged. Weekly margin stayed between about -Rs 23 and -Rs 20, with no clear path to break-even.',
 'Free delivery does not pay. Night orders per user rose 14.9% (95% CI about 10% to 19%), but variable margin per assigned user across all hours fell Rs 7.46 (CI -13.77 to -1.16). The lift decayed from 36.6% in week 1 to zero in week 8. No significant rise in day orders.',
 'With the Rs 25 fee, night orders lose Rs 8.29 each. By city this is an estimated profit of about Rs 11 (Bengaluru) and Rs 5 (Mumbai), against losses of about Rs 36 to 40 in Gurugram and Hyderabad, where store cost per order is near Rs 100.']),
 P('Risks and unknowns','Heading2'),*bullets([
 'The experiment tested the fee, not night delivery itself. It cannot show whether having nights at all builds a habit. A city or store holdout would.',
 'Halving night stores assumes orders move to the remaining stores without hurting delivery time or demand. This is untested, hence a trial.',
 'Eight weeks is short, and the city estimates exclude refunds. 85.7% of night customers ordered at night again, so closing could upset regulars.'])]
story=memo+[PageBreak(),P('Data quality (M1)','Heading1'),
 Table([['Issue','Rows','Fix'],['Raw rows','340,249',''],['Duplicate order rows (cross-system copies)','3,702','one per order_id + status'],
 ['UTC timestamps (legacy_pos)','102,224','+5:30 to IST'],['City spelling variants','13 spellings','mapped to 4 cities'],['Test orders (after dedup)','900','removed'],
 ['Refund rows (after dedup)','10,005','netted on original order, using its time'],['Cancelled (after dedup)','8,691','excluded'],['Clean delivered orders','316,981','']],
 colWidths=[220,80,190],style=[('GRID',(0,0),(-1,-1),.3,'grey'),('FONTSIZE',(0,0),(-1,-1),8)]),
 P('Refunds are stamped 6 hours after the order, so classifying them by their own time would move night refunds into the day.'),
 P('Margin definition: 22% x (GMV - discount) + delivery fee - rider cost by IST hour - Rs 7 packaging - night store cost (16 stores x 56 nights x Rs 2,300). Following the cost sheet, refunds are not deducted in the headline figure. All 896 store-nights had at least one order.'),
 P('Night users and day ordering (bonus): the randomised fee produced no significant change in day orders (+0.95%, p = 0.28). Comparing night users with others directly would be biased by self-selection.'),
 P('Forecast (bonus)','Heading2'),P(open('outputs/forecast.md').read()),
 P('AI judgment (M7)','Heading2'),P('AI wrote the first version of the SQL, Python, dashboard and memo. Checks: SQL answers were recomputed independently in pandas (crosscheck.py); duplicate pairs were compared field by field; refunds were matched to originals; sample ratio and pre-launch balance were tested. Tenure differs slightly between groups (standardised difference -0.026, p = 0.009), too small to plausibly explain the result.'),
 P('<b>One place AI was wrong:</b> [TO BE WRITTEN BY THE AUTHOR from their own review]'),
 PageBreak(),P('12 questions (M3)','Heading1'),pre('outputs/answers.md'),
 PageBreak(),P('Unit economics (M2)','Heading1'),pre('outputs/unit_economics.md'),
 PageBreak(),P('Experiment (M4)','Heading1'),pre('outputs/experiment.md')]
SimpleDocTemplate('outputs/report.pdf',leftMargin=45,rightMargin=45,topMargin=40,bottomMargin=40).build(story)
