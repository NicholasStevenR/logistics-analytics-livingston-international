# CUSMA/CETA Rules of Origin Utilization — FTA Preferential Tariff Audit | Logistics Analytics Portfolio

**Employer:** Livingston International | **Location:** Toronto, ON
**Role:** Freight Forwarder / Import-Export Coordinator
**Candidate:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111

---

## Project Overview

This project develops a CUSMA (Canada-United States-Mexico Agreement) and CETA (Canada-EU Comprehensive Economic and Trade Agreement) preferential tariff utilization audit framework for Livingston International's customs brokerage client portfolio. The analysis identifies the gap between the percentage of shipments technically eligible for FTA preferential treatment and those actually claiming it — across the top 10 HS commodity chapters — and quantifies the duty savings opportunity for Livingston's clients from closing that utilization gap through improved rules of origin documentation and shipper education. As Canada's leading customs broker, Livingston International's ability to proactively identify and recover FTA duty savings is a core client value proposition and differentiator in the customs brokerage market.

## Trade Operations Context

Canada has implemented over 15 free trade agreements providing preferential tariff rates for eligible goods from partner countries. CUSMA (replacing NAFTA) provides zero or near-zero duty rates for most goods originating in the US and Mexico that meet the agreement's rules of origin (ROO) — defined through tariff classification changes, regional value content (RVC) thresholds, or specific process requirements depending on the HS chapter. CETA provides preferential rates for EU-origin goods, with textile and apparel chapters requiring specific fiber-forward or yarn-forward production processes to qualify. CPTPP provides preferences for 11 Pacific partner countries. Despite these agreements' availability, many Canadian importers leave significant duty savings unclaimed because their suppliers fail to provide proper origin documentation (CUSMA origin certifications, EUR.1 Movement Certificates, or CETA supplier declarations) or because the importer's customs broker has not identified the eligibility opportunity. For Livingston International, conducting utilization audits that identify and close these gaps is a tangible service — generating measurable client ROI through duty savings. This project applies CIFFA knowledge in FTA rules of origin, certificate of origin documentation, and Canadian Customs Tariff classification to a practical utilization analytics framework.

## Analytics Methodology

### Chart 1: Top 10 HS Chapters by Import Volume — Livingston Portfolio

- **Metric:** Annual shipment count per HS chapter for Livingston International's customs brokerage client portfolio, ranked by volume and colour-coded to highlight top-2 chapters
- **Data Source:** Simulated annual import portfolio covering 10 HS chapters (350–2,420 shipments/chapter/year)
- **Key Features:** Horizontal bar chart with TEAL highlights for top-2 chapters (Ch.87 Vehicles: 2,420 shipments; Ch.84 Machinery: 1,850 shipments); value labels for quick reference
- **Key Finding:** HS Chapters 87 (Vehicles) and 84 (Machinery) dominate the portfolio — consistent with Canada's automotive sector and industrial equipment import profile. Both chapters have specific CUSMA rules of origin (vehicles require 75% regional value content under CUSMA's auto ROO provisions) and require detailed origin certification documentation from US/Mexican suppliers. Chapter 62 (Woven Apparel) shows the largest FTA utilization gap despite being a smaller volume chapter, due to the complexity of CETA's fiber-forward rule requiring EU origin for all yarn and fabric inputs.

### Chart 2: CUSMA/CETA FTA Utilization vs. Eligible Rate by Commodity

- **Metric:** Percentage of shipments in each HS category that are FTA-eligible (eligible%) vs. percentage actually claiming preferential treatment (utilized%), showing the duty savings opportunity gap
- **Benchmark:** Target: FTA utilized rate at or above eligible rate (100% utilization of eligible shipments)
- **Key Finding:** The most significant utilization gap occurred in woven apparel (Ch.62): 73% of shipments were FTA-eligible under CETA but only 52% claimed the preferential rate — a 21-percentage-point gap. This gap is attributable to EU suppliers failing to provide EUR.1 Movement Certificates or CETA supplier declarations confirming EU origin, combined with Livingston's importers not actively requesting these documents at time of purchase. A similar gap of 16 percentage points was found in toys and sporting goods (Ch.95), where CUSMA eligibility was high but importer origin certification requests were inconsistent. Closing these gaps through Livingston's proactive supplier communication programs represents measurable duty savings for affected import clients.

## CIFFA Knowledge Demonstrated

This project directly demonstrates CIFFA curriculum knowledge in three areas. First, FTA rules of origin: understanding the tariff classification change, regional value content, and specific process tests that determine CUSMA/CETA eligibility for different HS chapters — including the automotive sector's 75% RVC requirement and the textile/apparel sector's fiber-forward rule. Second, origin documentation: knowledge of CUSMA origin certifications (the USMCA format replacing NAFTA Certificates of Origin), EUR.1 Movement Certificates, and CETA supplier declarations as the evidentiary documents required to support FTA preference claims at CBSA entry. Third, CBSA compliance risk: understanding that claiming FTA preference without adequate origin documentation exposes importers to CBSA post-audit reassessment under the Customs Act, with retroactive duty, interest, and AMPS penalty exposure. This audit framework helps Livingston's clients maximize legitimate FTA savings while maintaining documentation defensibility.

## Operational Implications

For Livingston International's customs brokerage operations, this utilization audit generates a concrete client advisory deliverable: a commodity-by-commodity FTA opportunity report quantifying unclaimed duty savings and specifying the documentation improvements required to capture them. For woven apparel clients importing from EU suppliers, Livingston's brokers can implement a standard EUR.1 request protocol — embedded in the importer's purchase order terms — ensuring origin documentation is provided at time of shipment rather than retroactively claimed under a CBSA post-entry amendment. For automotive parts clients, Livingston's CUSMA compliance team can implement annual supplier RVC certification reviews to confirm the 75% regional value content threshold is maintained as production processes evolve. These proactive services generate measurable client ROI and position Livingston as a strategic trade compliance partner rather than a transactional customs entry processor.

## Technical Implementation

- **Language:** Python 3.x (NumPy, matplotlib)
- **Analytics Engine:** FTA utilization gap analysis pipeline with HS chapter volume ranking and eligible vs. utilized rate comparison
- **Visualization:** Dual-chart layout (11.5"x4"), horizontal bar volume chart and grouped bar FTA utilization comparison, professional NAVY/TEAL brand colours
- **Output:** PNG charts embedded in ATS-clean PDF cover letter via Pillow aspect-ratio preservation

## Relevance to Livingston International

As Canada's largest customs broker, Livingston International's competitive advantage lies in identifying duty optimization opportunities that other brokers miss. This project's FTA utilization audit framework — combining HS chapter volume analysis with preferential tariff utilization gap identification — demonstrates exactly the customs brokerage analytics capability that would support Livingston's trade compliance advisory services across its Toronto and GTA client portfolio.
