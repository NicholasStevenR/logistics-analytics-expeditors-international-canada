# Project 2: Cargo Insurance Claim Rate & Loss Ratio by Transport Mode
**Expeditors International Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses cargo insurance claim performance across Expeditors International Canada's Trans-Pacific and North American import portfolio, tracking monthly consolidated claim rates and mode-specific loss ratios over a 24-month window. Expeditors' diversified cargo base — spanning consumer electronics, apparel, industrial components, and e-commerce fulfilment goods — creates a seasonally variable claim rate profile where the November pre-holiday cargo peak represents a concentrated annual risk window. The analysis identifies November as the highest-frequency claim month in both observation years and Air as the highest-loss-ratio mode, while Ocean FCL continues to demonstrate the most favourable loss ratio performance across all modes.

## Chart 1: Monthly Cargo Claim Rate vs. 2.0% ICC Target

The line chart tracks the monthly consolidated cargo claim rate against the 2.0% ICC target and 4.5% high-risk threshold.

For the majority of the 24-month observation period, Expeditors Canada's cargo claim rate held in a range below the 4.5% high-risk threshold. However, two November events produced the most significant claim rate spikes in the dataset:

**November Year 1** recorded a claim rate of **4.7%** — above the 4.5% high-risk threshold and the highest single-month reading in the observation period. November represents the highest-risk month for cargo claims across Expeditors Canada's portfolio for three compounding reasons: first, the concentration of pre-holiday consumer goods shipments (electronics, apparel, toys, and home goods) in the Trans-Pacific stream creates handling pressure at Vancouver and Toronto warehouses and cross-docks where cargo velocity is highest and individual consignment care is most likely to be compromised; second, cargo theft peaks in November as organised retail freight theft operations target the high-value consumer electronics and branded apparel entering the Canadian distribution network ahead of the holiday retail season; third, the compression of ocean discharge, customs clearance, and last-mile delivery timelines during November peak operations increases the frequency of mis-handling events that generate damage claims.

**December Year 1** (3.8%) showed partial recovery as the most intense November peak operations moderated, but remained elevated as residual claims from November cargo events continued to be processed through the insurance notification cycle.

**November Year 2** (4.3%) confirms the recurring nature of the holiday peak claim spike — slightly below Year 1, suggesting that enhanced pre-holiday cargo security and handling protocols implemented following the Year 1 event had a partial mitigating effect.

## Chart 2: Loss Ratio by Transport Mode vs. Target

The combined bar and line chart presents actual loss ratios against targets for each transport mode.

**Air** at **0.67** against a target of **0.62** is the highest-loss mode in the portfolio — a 0.05 gap above target that reflects the air-specific claim drivers discussed across Expeditors Canada's portfolio: physical shock during aircraft loading/unloading, pressure cycling during ascent and descent for sensitive electronics, and the elevated theft risk associated with high-value air cargo that moves through more intermediary handling points than ocean FCL.

**LCL (Less-than-Container-Load)** at **0.56** against a target of **0.52** is the second-highest loss ratio. LCL claim frequency is driven by co-loading compatibility risks and the increased number of physical handling events relative to FCL — each consolidation deconsolidation operation represents an additional touchpoint where cargo damage can occur.

**Road** at **0.48** against a target of **0.50** is marginally below target, reflecting controlled last-mile delivery performance for Expeditors Canada's inland distribution network.

**Ocean FCL** at **0.38** against a target of **0.44** is the portfolio's best-performing mode — performing significantly below (better than) its target. Ocean FCL's consistently low loss ratio reflects the stable, sealed container environment that eliminates co-loading exposure and the rigorous container inspection and cargo securing practices that Expeditors Canada's operations team applies at origin loading points.

## Analytical Insights

The November claim rate spikes of 4.7% (Year 1) and 4.3% (Year 2) call for a structured pre-holiday cargo security protocol covering October and November Trans-Pacific and air freight consignments. Expeditors Canada's November cargo advisory to clients should recommend: enhanced packaging for high-value electronics and branded apparel (outer carton reinforcement, strapping, and tamper-evident security tape); GPS tracker deployment for consignments with declared values exceeding CAD 50,000; and storage facility selection at Expeditors Canada's bonded warehouse rather than third-party cross-docks for any consignment assessed as high-theft-risk.

The Air loss ratio exceedance of 0.67 vs. 0.62 target warrants a packaging specification upgrade for air-routed high-value electronics, applying ISTA 2A or equivalent drop and vibration testing certification as a minimum standard for any consignment routed via air with a declared value above CAD 10,000 per piece.

Ocean FCL's below-target performance (0.38 vs. 0.44) provides the strongest argument for consolidation of high-value Trans-Pacific LCL shipments into FCL where volume justifies it. The 0.18 loss ratio gap between LCL (0.56) and FCL (0.38) represents a direct insurance cost saving and claim administration reduction for importers who move from LCL to FCL consolidation through Expeditors Canada's Trans-Pacific FCL programme.

## Skills Demonstrated

This project demonstrates knowledge of seasonal cargo insurance claim pattern analysis, holiday peak cargo security risk management, and mode-specific loss ratio monitoring for Trans-Pacific freight portfolios. Technical execution used Python with NumPy (seeded simulation, controlled holiday peak event injection) and Matplotlib (annotated claim rate line chart, combined bar/line chart for mode loss ratio comparison).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
