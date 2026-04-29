# Project 1: Trans-Pacific Ocean Freight Rate — Contract vs. Spot & Transit Time Performance
**Expeditors International Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses ocean freight rate dynamics and transit time performance on Expeditors International Canada's Trans-Pacific import corridor, comparing contracted carrier rates against spot market pricing over a 24-month observation window. The Trans-Pacific lane — covering China, Taiwan, South Korea, and Southeast Asia to Vancouver, Prince Rupert, and Toronto — is Expeditors Canada's highest-volume trade lane and the corridor where rate volatility and transit time variability have the greatest impact on client supply chain costs and production schedule reliability. The analysis identifies September blank sailing events as the primary rate spike driver and January Vancouver port weather delays as the primary transit time risk.

## Chart 1: Trans-Pacific Ocean Rate — Contract vs. Spot (USD/TEU)

The line chart tracks monthly contracted and spot freight rates for Expeditors Canada's Trans-Pacific FCL services over the full 24-month observation window. The shaded area where spot exceeds contract represents the premium cost incurred by non-contracted importers during peak capacity periods.

**Contracted rates** held in a stable band of approximately **USD 2,600–2,900/TEU** throughout the observation period. Expeditors Canada's long-term carrier agreements on Trans-Pacific services with the major ocean alliance carriers — including commitments on the AEX-4, TPX, and CKYHE service loops serving Vancouver and Prince Rupert from Shanghai, Ningbo, Busan, and Kaohsiung — provide rate certainty and guaranteed minimum allocation that is unavailable to importers booking on the spot market.

**Spot rates** were substantially more volatile, with two September peaks representing the primary cost risk:

**September Year 1** saw spot rates spike to **USD 4,600/TEU** — a premium of approximately USD 1,700–2,000/TEU above prevailing contract rates. September Trans-Pacific spot rate surges are driven by blank sailing announcements from ocean carriers managing capacity utilisation ahead of the North Pacific winter season: carriers consolidate voyages to improve load factors, reducing available spot market TEU inventory precisely when Canadian importers are positioning pre-holiday inventory from Asian factories. The September Year 1 surge was particularly acute because the blank sailing programme coincided with a late-August production surge from Chinese factories attempting to maximise pre-Golden Week export volumes before the October Lunar Calendar holiday period.

**September Year 2** (USD 4,200/TEU) produced a recurrence — slightly attenuated relative to Year 1, consistent with some contracted shipper mitigation through advanced booking and rolling allocation management.

## Chart 2: Monthly Average Transit Time vs. 26-Day Target

The bar chart presents monthly average Trans-Pacific FCL transit times against the 26-day target and 28-day threshold.

Standard performance ranged from **24 to 27 days** in non-winter months, reflecting the typical 16-18 day ocean transit from Chinese origin ports plus 6-9 days for terminal operations, rail connection, and road delivery to inland Canadian points. However, winter port conditions at Vancouver produced two transit time exceedances:

**January Year 1** (27.8 days) reflects the combination of vessel speed reductions in North Pacific winter swells, reduced berth productivity at Deltaport and Centerm during cold-weather operations, and road carrier delays on interior British Columbia highway segments affected by January snowfall and black ice.

**January Year 2** (29.3 days) — the most significant transit time exceedance in the dataset — produced a 3.3-day deviation above the 26-day target. The Year 2 severity relative to Year 1 reflects compounding winter disruptions: vessel bunching from mid-December storm-related delays arriving at Vancouver simultaneously in January, creating multi-day berth queue waits that are distributed across all consignments regardless of cargo priority.

## Analytical Insights

The September spot rate premium of USD 1,700–2,000/TEU over Expeditors Canada's contracted rate creates a compelling financial case for Canadian importers to commit to contracted Trans-Pacific capacity. An importer moving ten TEU per month in September under spot booking pays USD 17,000–20,000 more than under Expeditors Canada's contracted arrangement — a premium that significantly exceeds the typical annual capacity commitment cost for importers with consistent monthly Trans-Pacific volumes.

The January transit time exceedances call for a December pre-positioning advisory for all Canadian importers with January production or retail deadlines on Trans-Pacific goods. Any consignment with a January Canadian delivery requirement should be booked on a November or early December sailing to clear Vancouver port ahead of the January weather congestion window. For high-value shipments where a January transit delay would trigger a production halt or a retail shelf gap, Expeditors Canada's intermodal advisory team should offer a Prince Rupert routing option as a contingency: Prince Rupert's single-terminal, no-transshipment port model and CN Rail direct service to Toronto typically reduces Vancouver congestion exposure and can recover 1-2 days of transit time during peak Vancouver delay periods.

## Skills Demonstrated

This project demonstrates proficiency in Trans-Pacific ocean freight rate analysis, blank sailing impact assessment, and winter port congestion transit risk management. The dual-chart structure — monthly rate comparison with spot premium shading alongside transit time performance — mirrors the format used in carrier procurement reviews and client quarterly logistics performance presentations. Technical execution used Python with NumPy (seeded simulation, controlled blank sailing and weather event injection) and Matplotlib (dual line chart with fill-between premium shading, transit time bar chart with threshold annotation).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
