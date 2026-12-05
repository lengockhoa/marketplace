# SAP quick reference (well-known, stable T-codes)

Verify availability per release/Fiori app. In S/4HANA many classic T-codes still work in SAP GUI but Fiori apps are preferred; some were replaced (marked ⚠).

## General
SU3 user profile/defaults · SE16N data browser (display) · SE11 data dictionary · SM35/SM36 batch input/background jobs · SM37 job overview · SP01 spool · SM12 locks · SU53 last authorization check (for the failed user) · ST22 ABAP dumps · SLG1 application log · SPRO IMG (config — consultants only) · SCC4 clients · /n<tcode> start, /o<tcode> new session

## FI (Financial Accounting)
FB50 G/L posting · FB60 vendor invoice ⚠(S/4: Fiori) · FB70 customer invoice · F-02 general posting · FB03 display document · FB08 reverse document · F-53 outgoing payment · F-28 incoming payment · F110 payment run · FBL1N vendor line items · FBL5N customer line items · FAGLL03 G/L line items · FS00 G/L master · FK03/FD03 vendor/customer display · OB52 posting periods (config) · F.01 financial statements · F-03 clearing G/L · FAGLB03 G/L balances ⚠

## AA (Fixed assets)
AS01/AS02/AS03 create/change/display asset · ABZON acquisition w/o vendor · F-90 acquisition from vendor · ABAVN retirement · AFAB depreciation run · AW01N asset explorer

## CO (Controlling)
KS01/KS03 cost center · KA01/KA03 cost element ⚠ · KSB1 cost center line items · KE5Z/KE30 profitability reports · CJ20N project builder · KOB1 order line items · KO88 settle order

## MM (Materials/Purchasing)
ME51N purchase requisition · ME21N/ME22N/ME23N PO create/change/display · ME2xN PO reports (ME2N, ME2L, ME2M) · MIGO goods movement (GR/GI/transfer) · MIRO invoice verification · MM01/MM02/MM03 material master · MMBE stock overview · MB51 material document list · MB52 warehouse stock · ME31K contract · XK01 vendor ⚠(S/4: BP) · MIRO/ MR8M cancel invoice

## SD (Sales)
VA01/VA02/VA03 sales order · VL01N delivery · VL02N post goods issue · VF01 billing · VF02/VF03 · VA05 list of orders · VL10x delivery due list · VKM3 blocked orders · XD01 customer ⚠(S/4: BP) · FD32 credit management ⚠

## Business Partner (S/4HANA)
BP — vendor/customer unified master data (replaces XK01/XD01 etc.)

## PP / QM / PM / HR (high-level only)
CO01/CO02/CO03 production order · MD04 stock/requirements list · MD01 MRP run · CS01/CS03 BOM · CA01/CA03 routing · QA03 inspection lot · IW21/IW31 notification/order (PM) · PA30/PA20 HR master data (restricted — payroll data is confidential)

## Common error troubleshooting causes
- **"Posting period … not open"** → posting period variant (OB52) / period lock; ask finance key user.
- **"Account … not defined in chart / company code"** → G/L not extended to the company code (FS00).
- **"No authorization …"** → run SU53 right after the error and send the screenshot to Basis/security.
- **Document locked / "being processed by user"** → SM12 (Basis).
- **Number range exhausted/missing** → SNRO (consultant).
- **Currency/exchange rate missing** → OB08.

## Release differences to mention
ECC→S/4: Business Partner replaces customer/vendor masters; Universal Journal (ACDOCA) merges FI/CO line items; material number length 40; Fiori launchpad; MATDOC replaces MKPF/MSEG for material documents; many reports replaced by Fiori apps (check Fiori Apps Library).
