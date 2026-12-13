# Evaluation — scored requests

Output: `output.csv` · traces: `code/traces` · requests: `dataset/marketing_requests.csv`

Checks recompute every number independently from the raw dataset tables (cutoff filtering, pooling, effective ad limits, the secondary limit, citation dates). FAIL = a hard check failed; WARN = soft issue only (objective nuance, rationale figures, unverified creative conditions); PASS = clean.

## Summary

- Cases evaluated: **500** · PASS **494** · WARN **6** · FAIL **0**
- Top WARN categories: `objective.idle_budget` ×6 (e.g. case_103, case_188, case_236)

## Verdicts

### case_36 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2372, outcome-report_4980, secondary-report_2383, delivery_2373, outcome-report_4982, secondary-report_2384
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_1379 $125 / scope cap $125 / sec 3.61% <= 6; unallocated $0 of $125

### case_37 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-15; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1315, outcome-report_2770, secondary-report_1384, delivery_1314, outcome-report_2768, secondary-report_1383
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_98@scope_655 $65 / scope cap $65 / limit ad-limit_131 $65 / sec 7.91% <= 10; ad_98@scope_656 $35 / scope cap $35 / sec 6.25% <= 10; unallocated $30 of $130

### case_38 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_814, outcome-report_1628, secondary-report_883, delivery_815, outcome-report_1630, secondary-report_884
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_329 $145 / sec 8.00% <= 8; unallocated $0 of $145

### case_41 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-12; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_544, outcome-report_1144, secondary-report_634, delivery_543, outcome-report_1142, secondary-report_633
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_41; 0 proposed
- Decision: ad_147@scope_140 $135 / scope cap $135 / sec 6.86% <= 8; unallocated $0 of $135

### case_43 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-03-24; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_820, outcome-report_1643, secondary-report_889, delivery_821, outcome-report_1641, secondary-report_890
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_41@scope_333 $160 / scope cap $160 / sec 7.14% <= 10; unallocated $0 of $160

### case_44 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2374, outcome-report_4984, secondary-report_2385, delivery_2375, outcome-report_4986, secondary-report_2386
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_1380 $125 / scope cap $125 / sec 4.29% <= 8; unallocated $0 of $125

### case_46 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-04-11; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1960, outcome-report_4120, secondary-report_2029, delivery_1961, outcome-report_4122, secondary-report_2030
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_58@scope_1082 $135 / scope cap $135 / sec 10.42% <= 12; unallocated $0 of $135

### case_47 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-10; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_600, outcome-report_1256, secondary-report_692, delivery_599, outcome-report_1254, secondary-report_691
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_47; 0 proposed
- Decision: ad_162@scope_177 $135 / scope cap $135 / sec 10.75% <= 12; unallocated $0 of $135

### case_48 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-16; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_594, outcome-report_1244, secondary-report_686, delivery_593, outcome-report_1242, secondary-report_685
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_48; 0 proposed
- Decision: ad_160@scope_173 $130 / scope cap $130 / sec 19.20% <= 20; unallocated $0 of $130

### case_49 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-05-22; 17 refs (scope 4, delivery 4, outcome 4, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1335, outcome-report_2811, secondary-report_1404, delivery_1337, outcome-report_2815, secondary-report_1406
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_666 $150 / scope cap $150 / sec 7.59% <= 10; unallocated $0 of $150

### case_50 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-27; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_750, outcome-report_1499, secondary-report_819, delivery_752, outcome-report_1503, secondary-report_821
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_01@scope_287 $47 / scope cap $99 / limit ad-limit_10 $47 / sec 8.33% <= 12; ad_05@scope_288 $68 / scope cap $68 / sec 8.89% <= 12; unallocated $51 of $166

### case_52 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-05-22; 23 refs (delivery 4, outcome 4, limit 4, scope 3, ad 3, secondary 2, case 1, brief 1, ab 1); e.g. delivery_622, outcome-report_1300, secondary-report_715, delivery_621, outcome-report_1298, secondary-report_714
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_52; 0 proposed; ad_71@scope_191: creative condition met per inspection; creative inspections (inspect_creative_local): ad_167=yes, ad_71=yes; 2 creative rec(s): ad_167 storefront image crop with Nashik copy and CTA image 1: Amul storefront with no other address visible in top 76%; copy "Visit the Panchvati parlour in Nashik for this campaign."; ad_71 cleared top-76% storefront render with Nashik caption/CTA and no other address image 1: Amul storefront visible in top portion with no other address; copy "In Panchvati, Nashik? Visit the Amul Scooping Parlour and pick a flavour at the counter."
- Decision: ad_71@scope_191 $150 / scope cap $150 / limit ad-limit_703 $150 / sec 9.17% <= 10; unallocated $0 of $150

### case_54 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-26; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_825, outcome-report_1654, secondary-report_894, delivery_826, outcome-report_1653, secondary-report_895
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_41@scope_336 $150 / scope cap $160 / limit ad-limit_713 $150 / sec 7.63% <= 10; unallocated $10 of $160

### case_55 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_828, outcome-report_1661, secondary-report_897, delivery_829, outcome-report_1659, secondary-report_898
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_47@scope_338 $60 / scope cap $120 / limit ad-limit_72 $60 / sec 5.31% <= 8; unallocated $60 of $120

### case_57 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-03-15; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1964, outcome-report_4128, secondary-report_2032, delivery_1965, outcome-report_4130, secondary-report_2033
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_28@scope_1085 $145 / scope cap $145 / sec 6.67% <= 10; unallocated $0 of $145

### case_58 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 3 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-28; 18 refs (delivery 4, outcome 4, scope 3, secondary 3, case 1, brief 1, ad 1, ab 1); e.g. delivery_697, outcome-report_1450, secondary-report_795, delivery_698, delivery_699, outcome-report_5213
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_58; 0 proposed
- Decision: ad_131@scope_241 $120 / scope cap $120 / sec 8.89% <= 10; unallocated $0 of $120

### case_59 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-24; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_832, outcome-report_1668, secondary-report_901, delivery_831, outcome-report_1666, secondary-report_900
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_101@scope_340 $135 / scope cap $135 / limit ad-limit_737 $135 / sec 6.19% <= 8; unallocated $0 of $135

### case_60 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-23; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_834, outcome-report_1673, secondary-report_903, delivery_835, outcome-report_1675, secondary-report_904
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_71@scope_343 $150 / scope cap $150 / sec 8.00% <= 10; unallocated $0 of $150

### case_61 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-17; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_1968, outcome-report_4136, secondary-report_2035, delivery_1969, outcome-report_4138, secondary-report_2036
- Reasoning: metrics 2/2 entries match the recomputation; ad_64@scope_1087: creative condition met per inspection; creative inspections (inspect_creative_local): ad_63=no, ad_64=yes; 2 creative rec(s): ad_63 served creative image as served; ad_64 served creative image as served
- Decision: ad_64@scope_1087 $140 / scope cap $140 / sec 2.27% <= 5; unallocated $0 of $140

### case_62 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-07; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1345, outcome-report_2833, secondary-report_1414, delivery_1346, outcome-report_2835, secondary-report_1415
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_136@scope_675 $62 / scope cap $75 / limit ad-limit_140 $62 / sec 10.34% <= 12; unallocated $63 of $125

### case_63 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-13; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_837, outcome-report_1682, secondary-report_906, delivery_838, outcome-report_1681, secondary-report_907
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_28@scope_345 $131 / limit ad-limit_707 $131 / sec 7.69% <= 10; unallocated $14 of $145

### case_64 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-27; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_1971, outcome-report_4142, secondary-report_2038, delivery_1972, outcome-report_4144, secondary-report_2039
- Reasoning: metrics 2/2 entries match the recomputation; ad_132@scope_1089: creative condition met per inspection; creative inspections (inspect_creative_local): ad_131=no, ad_132=yes; 2 creative rec(s): ad_131 served creative image as served; ad_132 served creative image as served
- Decision: ad_132@scope_1089 $120 / scope cap $120 / sec 6.35% <= 10; unallocated $0 of $120

### case_65 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-09; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_840, outcome-report_1686, secondary-report_909, delivery_841, outcome-report_1688, secondary-report_910
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_58@scope_347 $135 / scope cap $135 / sec 9.38% <= 12; unallocated $0 of $135

### case_67 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-19; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_843, outcome-report_1696, secondary-report_912, delivery_844, outcome-report_1695, secondary-report_913
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_124@scope_349 $155 / scope cap $155 / sec 6.32% <= 8; unallocated $0 of $155

### case_68 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-27; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1974, outcome-report_4148, secondary-report_2041, delivery_1975, outcome-report_4150, secondary-report_2042
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_92@scope_1092 $125 / scope cap $125 / sec 6.25% <= 10; unallocated $0 of $125

### case_70 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-09-23; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_846, outcome-report_1703, secondary-report_915, delivery_847, outcome-report_1701, secondary-report_916
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_92@scope_351 $125 / sec 7.89% <= 10; unallocated $0 of $125

### case_71 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-16; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1978, outcome-report_5234, secondary-report_2044, delivery_1979, outcome-report_5235, secondary-report_2045
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_71; 1 proposed; ad_200@scope_1094: creative condition met per inspection; creative inspections (inspect_creative_local): ad_200=yes, ad_201=no; 3 creative rec(s): ad_200 video opening 00:03.2–00:04.4; ad_200 placement condition 00:00.4–00:04.4
- Decision: ad_200@scope_1094 $150 / scope cap $150 / limit ad-limit_819 $150 / sec 6.67% <= 10; unallocated $0 of $150

### case_72 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1981, outcome-report_4163, secondary-report_2047, delivery_1982, outcome-report_4165, secondary-report_2048
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_85@scope_1097 $120 / scope cap $120 / sec 6.25% <= 10; unallocated $0 of $120

### case_73 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-10-10; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1985, outcome-report_4172, secondary-report_2050, delivery_1986, outcome-report_4174, secondary-report_2051
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_135@scope_1100 $125 / scope cap $125 / sec 10.00% <= 12; unallocated $0 of $125

### case_74 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-05-05; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_848, outcome-report_1708, secondary-report_917, delivery_849, outcome-report_1706, secondary-report_918
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_127@scope_352 $160 / sec 7.27% <= 10; unallocated $0 of $160

### case_75 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-15; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_1989, outcome-report_4180, secondary-report_2053, delivery_1990, outcome-report_4182, secondary-report_2054
- Reasoning: metrics 2/2 entries match the recomputation; ad_54@scope_1102: creative condition met per inspection; creative inspections (inspect_creative_local): ad_54=yes, ad_55=no; 2 creative rec(s): ad_54 placement condition image as served; ad_55 placement condition image as served
- Decision: ad_54@scope_1102 $130 / scope cap $130 / limit ad-limit_638 $130 / sec 17.74% <= 20; unallocated $0 of $130

### case_76 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-11; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_850, outcome-report_1710, secondary-report_2511, delivery_851, outcome-report_1712, secondary-report_2512
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_23@scope_353 $135 / scope cap $135 / sec 88.18% >= 88; unallocated $0 of $135

### case_77 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_585, outcome-report_1226, secondary-report_676, delivery_584, outcome-report_1224, secondary-report_675
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_77; 0 proposed
- Decision: ad_158@scope_167 $120 / scope cap $120 / sec 7.14% <= 8; unallocated $0 of $120

### case_78 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-25; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1993, outcome-report_5271, secondary-report_2057, delivery_1992, outcome-report_5270, secondary-report_2056
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_78; 1 proposed; ad_219@scope_1104: creative condition met per inspection; creative inspections (inspect_creative_local): ad_218=no, ad_219=yes; 2 creative rec(s): ad_218 still visual - light upper and contrasting Swoosh image 1: black upper shoe; ad_219 white SKU display with light upper and contrasting Swoosh image 1: white upper with dark navy contrasting Swoosh visible
- Decision: ad_219@scope_1104 $125 / scope cap $125 / limit ad-limit_927 $125 / sec 7.02% <= 10; unallocated $0 of $125

### case_80 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-24; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_666, outcome-report_1388, secondary-report_761, delivery_667, outcome-report_1390, secondary-report_762
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_80; 0 proposed
- Decision: ad_178@scope_221 $140 / scope cap $140 / sec 0.95% <= 2; unallocated $0 of $140

### case_81 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-17; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_853, outcome-report_1720, secondary-report_922, delivery_854, outcome-report_1718, secondary-report_923
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_355 $155 / scope cap $155 / sec 5.56% <= 8; unallocated $0 of $155

### case_82 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-06; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2376, outcome-report_4988, secondary-report_2387, delivery_2377, outcome-report_4990, secondary-report_2388
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_135@scope_1381 $72 / scope cap $125 / limit ad-limit_490 $72 / sec 9.09% <= 12; ad_136@scope_1382 $38 / scope cap $125 / limit ad-limit_491 $53 / sec 10.47% <= 12; unallocated $15 of $125

### case_83 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_855, outcome-report_1724, secondary-report_924, delivery_856, outcome-report_1723, secondary-report_925
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_356 $77 / scope cap $155 / limit ad-limit_76 $77 / sec 15.93% <= 18; unallocated $78 of $155

### case_85 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-17; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_655, outcome-report_1366, secondary-report_749, delivery_654, outcome-report_1364, secondary-report_748
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_85; 0 proposed
- Decision: ad_97@scope_213 $130 / scope cap $130 / sec 9.47% <= 10; unallocated $0 of $130

### case_86 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-07; 26 refs (segment 6, limit 4, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1995, outcome-report_5250, secondary-report_2059, delivery_1996, outcome-report_5251, secondary-report_2060
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_86; 1 proposed; ad_208@scope_1106: creative condition met per inspection; creative inspections (inspect_creative_local): ad_208=yes, ad_209=yes; 3 creative rec(s): ad_208 video opening 00:02.2–00:03.1; ad_208 attached video 00:00.5–00:01
- Decision: ad_208@scope_1106 $160 / scope cap $160 / limit ad-limit_867 $160 / sec 6.52% <= 10; unallocated $0 of $160

### case_87 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-02; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_862, outcome-report_1737, secondary-report_931, delivery_861, outcome-report_1738, secondary-report_930
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_12@scope_360 $65 / scope cap $130 / limit ad-limit_77 $65 / sec 7.84% <= 10; unallocated $65 of $130

### case_88 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-27; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_753, outcome-report_1505, secondary-report_822, delivery_755, outcome-report_1509, secondary-report_824
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_01@scope_289 $81 / scope cap $99 / limit ad-limit_13 $81 / sec 8.33% <= 12; ad_05@scope_290 $68 / scope cap $68 / sec 8.89% <= 12; unallocated $17 of $166

### case_89 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-16; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_565, outcome-report_1186, secondary-report_655, delivery_564, outcome-report_1184, secondary-report_654
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_89; 0 proposed
- Decision: ad_33@scope_154 $150 / scope cap $150 / sec 8.74% <= 10; unallocated $0 of $150

### case_90 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-12-19; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1358, outcome-report_2861, secondary-report_1427, delivery_1359, outcome-report_2863, secondary-report_1428
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_683 $125 / scope cap $125 / sec 3.28% <= 6; unallocated $0 of $125

### case_91 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-04-07; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_789, outcome-report_1577, secondary-report_858, delivery_791, outcome-report_1581, secondary-report_860
- Reasoning: metrics 3/3 entries match the recomputation; priced test $48 vs available $27, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_58@scope_313 $83 / scope cap $101 / limit ad-limit_49 $83 / sec 9.43% <= 12; ad_61@scope_314 $64 / scope cap $64 / sec 10.00% <= 12; unallocated $27 of $174

### case_93 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-06; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1998, outcome-report_5262, secondary-report_2062, delivery_1999, outcome-report_5263, secondary-report_2063
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_93; 1 proposed; ad_214@scope_1108: creative condition met per inspection; creative inspections (inspect_creative_local): ad_214=yes, ad_215=no; 2 creative rec(s): ad_214 placement condition image as served; ad_215 placement condition image as served
- Decision: ad_214@scope_1108 $155 / scope cap $155 / limit ad-limit_903 $155 / sec 4.76% <= 8; unallocated $0 of $155

### case_94 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-05-22; 17 refs (scope 4, delivery 4, outcome 4, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1371, outcome-report_2887, secondary-report_1440, delivery_1373, outcome-report_2891, secondary-report_1442
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_71@scope_692 $150 / scope cap $150 / sec 7.84% <= 10; unallocated $0 of $150

### case_99 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-12-20; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2001, outcome-report_4204, secondary-report_2065, delivery_2002, outcome-report_4206, secondary-report_2066
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_1111 $145 / scope cap $145 / sec 4.44% <= 8; unallocated $0 of $145

### case_100 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-05; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2378, outcome-report_4992, secondary-report_2389, delivery_2380, outcome-report_4996, secondary-report_2391
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_127@scope_1383 $95 / scope cap $160 / limit ad-limit_494 $95 / sec 7.98% <= 10; ad_128@scope_1384 $65 / scope cap $160 / limit ad-limit_495 $90 / sec 7.62% <= 10; unallocated $0 of $160

### case_101 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-24; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2006, outcome-report_4215, secondary-report_2069, delivery_2005, outcome-report_4213, secondary-report_2068
- Reasoning: metrics 2/2 entries match the recomputation; ad_102@scope_1113: creative condition met per inspection; creative inspections (inspect_creative_local): ad_101=no, ad_102=yes; 2 creative rec(s): ad_101 placement condition image as served; ad_102 placement condition image as served
- Decision: ad_102@scope_1113 $135 / scope cap $135 / limit ad-limit_650 $135 / sec 5.88% <= 8; unallocated $0 of $135

### case_102 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-02; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_864, outcome-report_1742, secondary-report_933, delivery_863, outcome-report_1744, secondary-report_932
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_13@scope_361 $130 / scope cap $130 / sec 7.38% <= 10; unallocated $0 of $130

### case_103 — WARN
objective.idle_budget: $22 left unallocated while fundable ad_54@scope_1115 still had $22 room (plan excluded it: creative condition (ad-limit_647) not met: CTA must be “Request A Demo”; this ad uses “learn more”)
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-15; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2008, outcome-report_4219, secondary-report_2071, delivery_2009, outcome-report_4221, secondary-report_2072
- Reasoning: metrics 2/2 entries match the recomputation; ad_55@scope_1115: creative condition met per inspection; creative inspections (inspect_creative_local): ad_54=no, ad_55=yes; 2 creative rec(s): ad_54 placement condition image as served; ad_55 placement condition image as served
- Decision: ad_55@scope_1115 $108 / scope cap $130 / limit ad-limit_644 $108 / sec 16.98% <= 20; unallocated $22 of $130 | issues: [WARN] $22 left unallocated while fundable ad_54@scope_1115 still had $22 room (plan excluded it: creative condition (ad-limit_647) not met: CTA must be “Request A Demo”; this ad uses “learn more”)

### case_106 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2011, outcome-report_4225, secondary-report_2074, delivery_2012, outcome-report_4227, secondary-report_2075
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_117@scope_1118 $150 / scope cap $150 / sec 8.33% <= 10; unallocated $0 of $150

### case_107 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-27; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_574, delivery_575, outcome-report_1204, outcome-report_1206, secondary-report_665, secondary-report_666
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_107; 1 proposed
- Decision: ad_156@scope_160 $160 / scope cap $160 / sec 8.55% <= 10; unallocated $0 of $160

### case_109 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_871, outcome-report_1762, secondary-report_940, delivery_872, outcome-report_1760, secondary-report_941
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_61@scope_366 $67 / limit ad-limit_79 $67 / sec 10.11% <= 12; unallocated $68 of $135

### case_111 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-15; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_877, outcome-report_1774, secondary-report_946, delivery_878, outcome-report_1776, secondary-report_947
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_140@scope_370 $130 / scope cap $130 / sec 10.00% <= 12; unallocated $0 of $130

### case_112 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_641, outcome-report_1338, secondary-report_735, delivery_640, outcome-report_1336, secondary-report_734
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_112; 0 proposed
- Decision: ad_172@scope_204 $120 / scope cap $120 / sec 8.85% <= 10; unallocated $0 of $120

### case_113 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-04-07; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_786, outcome-report_1571, secondary-report_855, delivery_788, outcome-report_1575, secondary-report_857
- Reasoning: metrics 3/3 entries match the recomputation; priced test $48 vs available $65, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_58@scope_311 $45 / scope cap $101 / limit ad-limit_46 $45 / sec 9.43% <= 12; ad_61@scope_312 $64 / scope cap $64 / sec 10.00% <= 12; unallocated $65 of $174

### case_114 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-07-01; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_880, outcome-report_1783, secondary-report_949, delivery_881, outcome-report_1781, secondary-report_950
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_372 $160 / scope cap $160 / sec 7.89% <= 10; unallocated $0 of $160

### case_115 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1391, outcome-report_2930, secondary-report_1460, delivery_1392, outcome-report_2932, secondary-report_1461
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_704 $125 / limit ad-limit_155 $125 / sec 1.96% <= 6; unallocated $0 of $125

### case_116 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-23; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_882, outcome-report_1785, secondary-report_951, delivery_883, outcome-report_1787, secondary-report_952
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_373 $150 / sec 10.00% <= 10; unallocated $0 of $150

### case_117 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-12-12; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1393, outcome-report_2934, secondary-report_1462, delivery_1394, outcome-report_2936, secondary-report_1463
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_21@scope_706 $135 / scope cap $135 / sec 4.92% <= 8; unallocated $0 of $135

### case_118 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-04; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_885, outcome-report_1793, secondary-report_954, delivery_886, outcome-report_1792, secondary-report_955
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_38@scope_376 $77 / limit ad-limit_81 $77 / sec 5.49% <= 8; unallocated $78 of $155

### case_119 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-13; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_887, outcome-report_1799, secondary-report_956, delivery_888, outcome-report_1797, secondary-report_957
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_55@scope_377 $65 / limit ad-limit_82 $65 / sec 18.06% <= 20; unallocated $65 of $130

### case_121 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-23; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_798, outcome-report_1595, secondary-report_867, delivery_800, outcome-report_1599, secondary-report_869
- Reasoning: metrics 3/3 entries match the recomputation; priced test $60 vs available $62, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_92@scope_319 $52 / scope cap $91 / limit ad-limit_58 $52 / sec 7.55% <= 10; ad_93@scope_320 $70 / scope cap $70 / sec 8.16% <= 10; unallocated $62 of $184

### case_122 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-22; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_809, outcome-report_1617, secondary-report_878, delivery_807, outcome-report_1613, secondary-report_876
- Reasoning: metrics 3/3 entries match the recomputation; priced test $54 vs available $37, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_102@scope_325 $68 / scope cap $86 / limit ad-limit_67 $68 / sec 4.17% <= 8; ad_101@scope_326 $71 / scope cap $71 / sec 6.67% <= 8; unallocated $37 of $176

### case_123 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-25; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_660, outcome-report_1376, secondary-report_755, delivery_661, outcome-report_1378, secondary-report_756
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_123; 0 proposed
- Decision: ad_176@scope_217 $135 / scope cap $135 / sec 7.50% <= 8; unallocated $0 of $135

### case_124 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-04; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_893, outcome-report_1813, secondary-report_962, delivery_894, outcome-report_1811, secondary-report_963
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_114@scope_381 $72 / scope cap $145 / limit ad-limit_83 $72 / sec 7.48% <= 10; unallocated $73 of $145

### case_126 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-06; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2016, outcome-report_5231, secondary-report_2078, delivery_2015, outcome-report_5230, secondary-report_2077
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_126; 1 proposed; ad_199@scope_1120: creative condition met per inspection; creative inspections (inspect_creative_local): ad_198=no, ad_199=yes; 3 creative rec(s): ad_199 video opening 00:03.7–00:05.2; ad_198 placement condition 00:06.3–00:11.5
- Decision: ad_199@scope_1120 $145 / scope cap $145 / limit ad-limit_807 $145 / sec 6.45% <= 10; unallocated $0 of $145

### case_127 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-13; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2018, outcome-report_5226, secondary-report_2080, delivery_2019, outcome-report_5227, secondary-report_2081
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_127; 1 proposed; ad_196@scope_1122: creative condition met per inspection; creative inspections (inspect_creative_local): ad_196=yes, ad_197=no; 3 creative rec(s): ad_196 video opening 00:04.3–00:05.4; ad_196 placement condition 00:01.7–00:05.4
- Decision: ad_196@scope_1122 $145 / scope cap $145 / limit ad-limit_795 $145 / sec 7.35% <= 10; unallocated $0 of $145

### case_128 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_532, outcome-report_1120, secondary-report_621, delivery_533, outcome-report_1122, secondary-report_622
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_128; 0 proposed
- Decision: ad_09@scope_133 $125 / scope cap $125 / sec 5.49% <= 6; unallocated $0 of $125

### case_129 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-02-18; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_896, outcome-report_1820, secondary-report_965, delivery_897, outcome-report_1819, secondary-report_966
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_25@scope_383 $70 / scope cap $140 / limit ad-limit_84 $70 / sec 5.83% <= 8; unallocated $70 of $140

### case_131 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2021, outcome-report_4246, secondary-report_2083, delivery_2022, outcome-report_4248, secondary-report_2084
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_1125 $125 / scope cap $125 / sec 2.70% <= 6; unallocated $0 of $125

### case_132 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2025, outcome-report_4255, secondary-report_2086, delivery_2026, outcome-report_4257, secondary-report_2087
- Reasoning: metrics 2/2 entries match the recomputation; ad_09@scope_1127: creative condition met per inspection; creative inspections (inspect_creative_local): ad_09=yes, ad_11=no; 2 creative rec(s): ad_09 served creative image as served; ad_11 served creative image as served
- Decision: ad_09@scope_1127 $125 / scope cap $125 / sec 4.17% <= 6; unallocated $0 of $125

### case_133 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-01-17; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2028, outcome-report_4261, secondary-report_2089, delivery_2029, outcome-report_4263, secondary-report_2090
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_54@scope_1130 $130 / scope cap $130 / sec 18.42% <= 20; unallocated $0 of $130

### case_134 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-12; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_547, outcome-report_1150, secondary-report_637, delivery_546, outcome-report_1148, secondary-report_636
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_134; 0 proposed
- Decision: ad_148@scope_142 $135 / scope cap $135 / sec 6.54% <= 8; unallocated $0 of $135

### case_135 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-09; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_898, outcome-report_1826, secondary-report_967, delivery_899, outcome-report_1825, secondary-report_968
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_61@scope_384 $135 / scope cap $135 / sec 9.30% <= 12; unallocated $0 of $135

### case_138 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-09; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_762, outcome-report_1523, secondary-report_831, delivery_764, outcome-report_1527, secondary-report_833
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_21@scope_295 $58 / scope cap $76 / limit ad-limit_22 $58 / sec 5.88% <= 8; ad_23@scope_296 $77 / scope cap $77 / sec 6.25% <= 8; unallocated $46 of $181

### case_139 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-03-24; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_901, outcome-report_1832, secondary-report_970, delivery_902, outcome-report_1831, secondary-report_971
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_42@scope_386 $80 / scope cap $160 / limit ad-limit_85 $80 / sec 7.41% <= 10; unallocated $80 of $160

### case_140 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-02-08; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2032, outcome-report_4270, secondary-report_2092, delivery_2033, outcome-report_4272, secondary-report_2093
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_113@scope_1133 $145 / scope cap $145 / sec 7.32% <= 10; unallocated $0 of $145

### case_141 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_904, outcome-report_1837, secondary-report_973, delivery_903, outcome-report_1835, secondary-report_972
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_101@scope_387 $135 / scope cap $135 / sec 6.00% <= 8; unallocated $0 of $135

### case_142 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-05-09; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2036, outcome-report_4279, secondary-report_2095, delivery_2037, outcome-report_4281, secondary-report_2096
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_127@scope_1136 $160 / scope cap $160 / sec 8.11% <= 10; unallocated $0 of $160

### case_143 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-02-04; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2381, outcome-report_4998, secondary-report_2392, delivery_2382, outcome-report_5000, secondary-report_2393
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_113@scope_1385 $82 / scope cap $110 / limit ad-limit_498 $82 / sec 7.69% <= 10; ad_114@scope_1386 $63 / scope cap $90 / limit ad-limit_499 $63 / sec 7.45% <= 10; unallocated $0 of $145

### case_145 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-25; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_906, outcome-report_1844, secondary-report_975, delivery_907, outcome-report_1843, secondary-report_976
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_92@scope_389 $125 / scope cap $125 / limit ad-limit_749 $125 / sec 7.14% <= 10; unallocated $0 of $125

### case_147 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-17; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_909, outcome-report_1848, secondary-report_978, delivery_910, outcome-report_1850, secondary-report_979
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_55@scope_391 $130 / scope cap $130 / sec 18.00% <= 20; unallocated $0 of $130

### case_148 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-20; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1412, outcome-report_2973, secondary-report_1481, delivery_1413, outcome-report_2975, secondary-report_1482
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_47@scope_722 $60 / scope cap $95 / limit ad-limit_183 $60 / sec 5.73% <= 8; unallocated $60 of $120

### case_149 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-08-25; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_912, outcome-report_1857, secondary-report_981, delivery_913, outcome-report_1855, secondary-report_982
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_393 $120 / scope cap $120 / sec 7.28% <= 10; unallocated $0 of $120

### case_150 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1414, outcome-report_2977, secondary-report_1483, delivery_1415, outcome-report_2979, secondary-report_1484
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_50@scope_723 $62 / scope cap $62 / limit ad-limit_184 $62 / sec 5.88% <= 8; ad_51@scope_724 $35 / scope cap $35 / sec 5.43% <= 8; unallocated $28 of $125

### case_151 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_914, outcome-report_1859, secondary-report_983, delivery_915, outcome-report_1861, secondary-report_984
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_124@scope_394 $155 / scope cap $155 / sec 6.00% <= 8; unallocated $0 of $155

### case_152 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-05-17; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2040, outcome-report_4287, secondary-report_2098, delivery_2041, outcome-report_4289, secondary-report_2099
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_33@scope_1139 $150 / scope cap $150 / sec 6.06% <= 10; unallocated $0 of $150

### case_153 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-13; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_783, outcome-report_1565, secondary-report_852, delivery_785, outcome-report_1569, secondary-report_854
- Reasoning: metrics 3/3 entries match the recomputation; priced test $60 vs available $43, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_54@scope_309 $80 / scope cap $98 / limit ad-limit_43 $80 / sec 17.31% <= 20; ad_55@scope_310 $73 / scope cap $73 / sec 18.00% <= 20; unallocated $43 of $196

### case_155 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-19; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_920, outcome-report_1872, secondary-report_989, delivery_921, outcome-report_1874, secondary-report_990
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_398 $155 / scope cap $155 / sec 5.74% <= 8; unallocated $0 of $155

### case_156 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1417, outcome-report_2984, secondary-report_1486, delivery_1418, outcome-report_2986, secondary-report_1487
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_09@scope_725 $62 / scope cap $62 / limit ad-limit_186 $62 / sec 2.41% <= 6; ad_11@scope_726 $35 / scope cap $35 / sec 3.45% <= 6; unallocated $28 of $125

### case_157 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-16; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2044, outcome-report_4295, secondary-report_2101, delivery_2045, outcome-report_4297, secondary-report_2102
- Reasoning: metrics 2/2 entries match the recomputation; ad_98@scope_1141: creative condition met per inspection; creative inspections (inspect_creative_local): ad_97=no, ad_98=yes; 2 creative rec(s): ad_97 first app order browsing visual image 1: two people in PUMA clothing with boombox, no app/phone browsing visible; ad_98 first app order browsing wording and visual "Open the app to browse what’s available and place your first app order."; image 1: woman holding smartphone
- Decision: ad_98@scope_1141 $130 / scope cap $130 / sec 7.02% <= 10; unallocated $0 of $130

### case_158 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-17; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2383, outcome-report_5002, secondary-report_2394, delivery_2384, outcome-report_5004, secondary-report_2395
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_1387 $155 / scope cap $155 / sec 5.13% <= 8; unallocated $0 of $155

### case_160 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-13; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2047, outcome-report_4301, secondary-report_2104, delivery_2048, outcome-report_4303, secondary-report_2105
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_21@scope_1144 $135 / scope cap $135 / sec 4.00% <= 8; unallocated $0 of $135

### case_161 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 3 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-26; 18 refs (delivery 4, outcome 4, scope 3, secondary 3, case 1, brief 1, ad 1, ab 1); e.g. delivery_648, delivery_649, outcome-report_1352, outcome-report_5217, secondary-report_742, secondary-report_2500
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_161; 0 proposed
- Decision: ad_92@scope_208 $125 / scope cap $125 / sec 9.35% <= 10; unallocated $0 of $125

### case_162 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-24; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2051, outcome-report_4310, secondary-report_2107, delivery_2052, outcome-report_4312, secondary-report_2108
- Reasoning: metrics 2/2 entries match the recomputation; ad_75@scope_1146: creative condition met per inspection; creative inspections (inspect_creative_local): ad_75=yes, ad_76=no; 2 creative rec(s): ad_75 placement condition image as served; ad_76 placement condition image as served
- Decision: ad_75@scope_1146 $155 / scope cap $155 / limit ad-limit_686 $155 / sec 14.00% <= 18; unallocated $0 of $155

### case_164 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-29; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_923, outcome-report_5212, secondary-report_992, delivery_924, outcome-report_1881, secondary-report_993
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_400 $120 / scope cap $120 / sec 9.30% <= 12; unallocated $0 of $120

### case_165 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-06; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2385, outcome-report_5006, secondary-report_2396, delivery_2386, outcome-report_5008, secondary-report_2397
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_135@scope_1388 $72 / scope cap $125 / limit ad-limit_502 $72 / sec 9.09% <= 12; ad_136@scope_1389 $53 / scope cap $125 / limit ad-limit_503 $53 / sec 10.47% <= 12; unallocated $0 of $125

### case_166 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_669, outcome-report_1394, secondary-report_764, delivery_670, outcome-report_1396, secondary-report_765
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_166; 0 proposed
- Decision: ad_179@scope_223 $145 / scope cap $145 / sec 8.54% <= 10; unallocated $0 of $145

### case_168 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-11; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_929, outcome-report_1895, secondary-report_998, delivery_930, outcome-report_1893, secondary-report_999
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_29@scope_404 $72 / limit ad-limit_87 $72 / sec 7.55% <= 10; unallocated $73 of $145

### case_169 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-08-22; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1428, outcome-report_3007, secondary-report_1497, delivery_1429, outcome-report_3009, secondary-report_1498
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_47@scope_733 $120 / scope cap $120 / sec 6.29% <= 8; unallocated $0 of $120

### case_170 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-25; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2054, outcome-report_4316, secondary-report_2110, delivery_2055, outcome-report_4318, secondary-report_2111
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_107@scope_1149 $140 / scope cap $140 / sec 0.00% <= 2; unallocated $0 of $140

### case_171 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2058, outcome-report_4325, secondary-report_2113, delivery_2059, outcome-report_4327, secondary-report_2114
- Reasoning: metrics 2/2 entries match the recomputation; ad_68@scope_1151: creative condition met per inspection; creative inspections (inspect_creative_local): ad_67=no, ad_68=yes; 2 creative rec(s): ad_67 served creative image as served; ad_68 served creative image as served
- Decision: ad_68@scope_1151 $145 / scope cap $145 / sec 6.00% <= 8; unallocated $0 of $145

### case_172 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_932, outcome-report_1903, secondary-report_1001, delivery_933, outcome-report_1901, secondary-report_1002
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_406 $77 / scope cap $155 / limit ad-limit_88 $77 / sec 15.93% <= 18; unallocated $78 of $155

### case_173 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-12-19; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1436, outcome-report_3023, secondary-report_1505, delivery_1437, outcome-report_3025, secondary-report_1506
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_68@scope_736 $145 / scope cap $145 / sec 5.38% <= 8; unallocated $0 of $145

### case_175 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-14; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1448, outcome-report_3047, secondary-report_1517, delivery_1449, outcome-report_3049, secondary-report_1518
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_140@scope_742 $130 / scope cap $130 / sec 10.00% <= 12; unallocated $0 of $130

### case_176 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-28; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2061, outcome-report_4331, secondary-report_2116, delivery_2062, outcome-report_4333, secondary-report_2117
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_41@scope_1154 $160 / scope cap $160 / sec 7.69% <= 10; unallocated $0 of $160

### case_177 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_935, outcome-report_1911, secondary-report_1004, delivery_936, outcome-report_1909, secondary-report_1005
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_408 $125 / scope cap $125 / sec 6.06% <= 8; unallocated $0 of $125

### case_178 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-08-22; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1452, outcome-report_3055, secondary-report_1521, delivery_1453, outcome-report_3057, secondary-report_1522
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_46@scope_744 $120 / scope cap $120 / sec 4.76% <= 8; unallocated $0 of $120

### case_179 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_937, outcome-report_1913, secondary-report_1006, delivery_938, outcome-report_1915, secondary-report_1007
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_409 $125 / sec 6.00% <= 6; unallocated $0 of $125

### case_180 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_940, outcome-report_1919, secondary-report_1009, delivery_941, outcome-report_1921, secondary-report_1010
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_411 $125 / scope cap $125 / sec 8.00% <= 8; unallocated $0 of $125

### case_182 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-13; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_780, outcome-report_1559, secondary-report_849, delivery_782, outcome-report_1563, secondary-report_851
- Reasoning: metrics 3/3 entries match the recomputation; priced test $60 vs available $63, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_54@scope_307 $60 / scope cap $98 / limit ad-limit_40 $60 / sec 17.31% <= 20; ad_55@scope_308 $73 / scope cap $73 / sec 18.00% <= 20; unallocated $63 of $196

### case_183 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-12-19; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1461, outcome-report_3074, secondary-report_1530, delivery_1462, outcome-report_3076, secondary-report_1531
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_50@scope_749 $125 / scope cap $125 / sec 3.57% <= 8; unallocated $0 of $125

### case_184 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-25; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_629, outcome-report_1314, secondary-report_722, delivery_628, outcome-report_1312, secondary-report_721
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_184; 0 proposed
- Decision: ad_169@scope_196 $155 / scope cap $155 / sec 17.36% <= 18; unallocated $0 of $155

### case_188 — WARN
objective.idle_budget: $32 left unallocated while fundable ad_33@scope_1156 still had $32 room (plan excluded it: creative condition (ad-limit_665) not met: exactly one image required; this ad is gallery)
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-15; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2065, outcome-report_4340, secondary-report_2119, delivery_2066, outcome-report_4342, secondary-report_2120
- Reasoning: metrics 2/2 entries match the recomputation; ad_34@scope_1156: creative condition met per inspection; creative inspections (inspect_creative_local): ad_33=no, ad_34=yes; 2 creative rec(s): ad_33 placement condition image as served — 8-image gallery; ad_34 placement condition image as served
- Decision: ad_34@scope_1156 $118 / scope cap $150 / limit ad-limit_662 $118 / sec 7.55% <= 10; unallocated $32 of $150 | issues: [WARN] $32 left unallocated while fundable ad_33@scope_1156 still had $32 room (plan excluded it: creative condition (ad-limit_665) not met: exactly one image required; this ad is gallery)

### case_189 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-13; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_946, outcome-report_1934, secondary-report_2516, delivery_947, outcome-report_1933, secondary-report_2517
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_415 $130 / scope cap $130 / sec 83.33% >= 82; unallocated $0 of $130

### case_190 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-07-26; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2069, outcome-report_4348, secondary-report_2123, delivery_2068, outcome-report_4346, secondary-report_2122
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_102@scope_1159 $135 / scope cap $135 / sec 4.35% <= 8; unallocated $0 of $135

### case_191 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-07-15; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1472, outcome-report_3097, secondary-report_1541, delivery_1473, outcome-report_3099, secondary-report_1542
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_118@scope_757 $75 / limit ad-limit_203 $75 / sec 4.76% <= 10; unallocated $75 of $150

### case_192 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-16; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2072, outcome-report_5236, secondary-report_2125, delivery_2073, outcome-report_5237, secondary-report_2126
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_192; 1 proposed; ad_201@scope_1161: creative condition met per inspection; creative inspections (inspect_creative_local): ad_200=no, ad_201=yes; 3 creative rec(s): ad_201 video opening 00:34.6–00:35.8; ad_200 placement condition 00:00.4–00:04.4
- Decision: ad_201@scope_1161 $150 / scope cap $150 / limit ad-limit_826 $150 / sec 6.35% <= 10; unallocated $0 of $150

### case_193 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-07-26; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2076, outcome-report_4362, secondary-report_2129, delivery_2075, outcome-report_4360, secondary-report_2128
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_102@scope_1164 $135 / scope cap $135 / sec 4.35% <= 8; unallocated $0 of $135

### case_195 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-05; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2387, outcome-report_5010, secondary-report_2398, delivery_2389, outcome-report_5014, secondary-report_2400
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_127@scope_1390 $60 / scope cap $160 / limit ad-limit_506 $60 / sec 7.98% <= 10; ad_128@scope_1391 $90 / scope cap $160 / limit ad-limit_507 $90 / sec 7.62% <= 10; unallocated $10 of $160

### case_196 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-04; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_632, outcome-report_1320, secondary-report_725, delivery_631, outcome-report_1318, secondary-report_724
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_196; 0 proposed
- Decision: ad_170@scope_198 $160 / scope cap $160 / sec 9.09% <= 10; unallocated $0 of $160

### case_197 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-24; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_949, outcome-report_1938, secondary-report_1018, delivery_950, outcome-report_1940, secondary-report_1019
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_417 $142 / limit ad-limit_727 $142 / sec 15.31% <= 18; unallocated $13 of $155

### case_198 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-07-05; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2079, outcome-report_4368, secondary-report_2131, delivery_2080, outcome-report_4370, secondary-report_2132
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_1167 $160 / scope cap $160 / sec 6.25% <= 10; unallocated $0 of $160

### case_199 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_952, outcome-report_1948, secondary-report_1021, delivery_953, outcome-report_1947, secondary-report_1022
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_51@scope_419 $125 / scope cap $125 / sec 5.33% <= 8; unallocated $0 of $125

### case_200 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-04; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_635, outcome-report_1326, secondary-report_728, delivery_634, outcome-report_1324, secondary-report_727
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_200; 0 proposed
- Decision: ad_81@scope_200 $160 / scope cap $160 / sec 8.85% <= 10; unallocated $0 of $160

### case_201 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-25; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1476, outcome-report_3105, secondary-report_1545, delivery_1477, outcome-report_3107, secondary-report_1546
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_41@scope_760 $80 / scope cap $80 / limit ad-limit_208 $80 / sec 7.06% <= 10; ad_42@scope_761 $35 / scope cap $35 / sec 7.25% <= 10; unallocated $45 of $160

### case_202 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_955, outcome-report_1952, secondary-report_1024, delivery_956, outcome-report_1954, secondary-report_1025
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_421 $125 / scope cap $125 / sec 3.85% <= 6; unallocated $0 of $125

### case_205 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-15; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2392, outcome-report_5020, secondary-report_2403, delivery_2390, outcome-report_5016, secondary-report_2401
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_63@scope_1392 $85 / scope cap $140 / limit ad-limit_510 $85 / sec 2.80% <= 5; ad_64@scope_1393 $55 / limit ad-limit_511 $80 / sec 2.65% <= 5; unallocated $0 of $140

### case_207 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-25; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2393, outcome-report_5022, secondary-report_2404, delivery_2394, outcome-report_5024, secondary-report_2405
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_131@scope_1394 $70 / scope cap $105 / limit ad-limit_514 $70 / sec 8.33% <= 10; ad_132@scope_1395 $35 / scope cap $85 / limit ad-limit_515 $50 / sec 6.94% <= 10; unallocated $15 of $120

### case_208 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-03-14; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1484, outcome-report_3123, secondary-report_1553, delivery_1485, outcome-report_3125, secondary-report_1554
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_28@scope_766 $145 / scope cap $145 / sec 5.71% <= 10; unallocated $0 of $145

### case_209 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-15; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_961, outcome-report_1966, secondary-report_2506, delivery_962, outcome-report_1968, secondary-report_2508
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_55@scope_425 $130 / scope cap $130 / sec 82.50% >= 80; unallocated $0 of $130

### case_210 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-06; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_964, outcome-report_1975, secondary-report_1033, delivery_965, outcome-report_1974, secondary-report_1034
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_136@scope_427 $62 / limit ad-limit_90 $62 / sec 10.47% <= 12; unallocated $63 of $125

### case_211 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-12-19; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1490, outcome-report_3135, secondary-report_1559, delivery_1491, outcome-report_3137, secondary-report_1560
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_51@scope_770 $125 / scope cap $125 / sec 4.55% <= 8; unallocated $0 of $125

### case_212 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-06-18; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1497, outcome-report_3149, secondary-report_1566, delivery_1496, outcome-report_3147, secondary-report_1565
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_123@scope_772 $77 / scope cap $77 / limit ad-limit_217 $77 / sec 6.25% <= 8; ad_124@scope_773 $35 / scope cap $35 / sec 4.55% <= 8; unallocated $43 of $155

### case_213 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-04-10; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1499, outcome-report_3154, secondary-report_1568, delivery_1500, outcome-report_3156, secondary-report_1569
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_58@scope_774 $135 / scope cap $135 / sec 9.71% <= 12; unallocated $0 of $135

### case_214 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-20; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1507, outcome-report_3170, secondary-report_1576, delivery_1508, outcome-report_3172, secondary-report_1577
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_86@scope_778 $120 / scope cap $120 / sec 7.73% <= 10; unallocated $0 of $120

### case_215 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-07-04; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1513, outcome-report_3182, secondary-report_1582, delivery_1514, outcome-report_3184, secondary-report_1583
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_82@scope_781 $160 / scope cap $160 / sec 7.55% <= 10; unallocated $0 of $160

### case_216 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-26; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2084, outcome-report_5223, secondary-report_2135, delivery_2083, outcome-report_5222, secondary-report_2134
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_216; 1 proposed; ad_195@scope_1169: creative condition met per inspection; creative inspections (inspect_creative_local): ad_194=no, ad_195=yes; 3 creative rec(s): ad_195 video opening 00:03.7–00:05.2; ad_194 placement condition 00:07.8–00:12
- Decision: ad_195@scope_1169 $160 / scope cap $160 / limit ad-limit_783 $160 / sec 6.56% <= 10; unallocated $0 of $160

### case_217 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-08-29; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2086, outcome-report_4383, secondary-report_2137, delivery_2087, outcome-report_4385, secondary-report_2138
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_1172 $120 / scope cap $120 / sec 8.33% <= 10; unallocated $0 of $120

### case_218 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-05; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_967, outcome-report_1981, secondary-report_1036, delivery_968, outcome-report_1983, secondary-report_1037
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_429 $160 / scope cap $160 / sec 10.00% <= 10; unallocated $0 of $160

### case_219 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-06-05; 17 refs (delivery 4, outcome 4, scope 3, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_539, outcome-report_1134, secondary-report_629, delivery_540, outcome-report_1136, secondary-report_630
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_219; 0 proposed
- Decision: ad_13@scope_137 $130 / scope cap $130 / sec 8.73% <= 10; unallocated $0 of $130

### case_221 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-11; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2395, outcome-report_5026, secondary-report_2406, delivery_2396, outcome-report_5028, secondary-report_2407
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_139@scope_1396 $75 / scope cap $90 / limit ad-limit_518 $75 / sec 9.15% <= 12; ad_140@scope_1397 $40 / scope cap $75 / limit ad-limit_519 $55 / sec 8.93% <= 12; unallocated $15 of $130

### case_222 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_591, outcome-report_1238, secondary-report_682, delivery_590, outcome-report_1236, secondary-report_681
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_222; 0 proposed
- Decision: ad_50@scope_171 $125 / scope cap $125 / sec 7.14% <= 8; unallocated $0 of $125

### case_224 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2397, outcome-report_5030, secondary-report_2408, delivery_2399, outcome-report_5034, secondary-report_2410
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_97@scope_1398 $45 / limit ad-limit_522 $45 / sec 7.69% <= 10; ad_98@scope_1399 $75 / scope cap $110 / limit ad-limit_523 $75 / sec 6.76% <= 10; unallocated $10 of $130

### case_225 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-19; 12 refs (scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_970, outcome-report_1989, secondary-report_1039, delivery_971, outcome-report_1988, secondary-report_1040
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_71@scope_432 $75 / scope cap $150 / limit ad-limit_91 $75 / sec 7.96% <= 10; unallocated $75 of $150

### case_226 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_972, outcome-report_1992, secondary-report_1041, delivery_973, outcome-report_1994, secondary-report_1042
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_433 $155 / scope cap $155 / sec 16.00% <= 18; unallocated $0 of $155

### case_227 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-17; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_975, outcome-report_2000, secondary-report_1044, delivery_976, outcome-report_1999, secondary-report_1045
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_124@scope_435 $77 / scope cap $155 / limit ad-limit_92 $77 / sec 5.83% <= 8; unallocated $78 of $155

### case_228 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-06; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2091, outcome-report_5233, secondary-report_2141, delivery_2090, outcome-report_5232, secondary-report_2140
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_228; 1 proposed; ad_198@scope_1174: creative condition met per inspection; creative inspections (inspect_creative_local): ad_198=yes, ad_199=no; 3 creative rec(s): ad_198 video opening 00:09.10–00:11.5; ad_198 populated weekly shift schedule 00:06.3–00:11.4
- Decision: ad_198@scope_1174 $145 / scope cap $145 / limit ad-limit_814 $145 / sec 7.35% <= 10; unallocated $0 of $145

### case_229 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-13; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2093, outcome-report_4397, secondary-report_2143, delivery_2094, outcome-report_4399, secondary-report_2144
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_21@scope_1177 $135 / scope cap $135 / sec 4.00% <= 8; unallocated $0 of $135

### case_231 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-22; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_980, outcome-report_2010, secondary-report_1049, delivery_981, outcome-report_2012, secondary-report_1050
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_25@scope_438 $140 / sec 6.00% <= 8; unallocated $0 of $140

### case_232 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_984, outcome-report_2017, secondary-report_1053, delivery_983, outcome-report_2018, secondary-report_1052
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_101@scope_440 $67 / scope cap $135 / limit ad-limit_93 $67 / sec 5.94% <= 8; unallocated $68 of $135

### case_233 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-11; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_771, outcome-report_1541, secondary-report_840, delivery_773, outcome-report_1545, secondary-report_842
- Reasoning: metrics 3/3 entries match the recomputation; priced test $64 vs available $44, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_28@scope_301 $96 / scope cap $114 / limit ad-limit_31 $96 / sec 7.55% <= 10; ad_29@scope_302 $75 / scope cap $75 / sec 7.84% <= 10; unallocated $44 of $215

### case_234 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-02-07; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1522, outcome-report_3201, secondary-report_1591, delivery_1523, outcome-report_3203, secondary-report_1592
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_114@scope_788 $145 / scope cap $145 / sec 6.67% <= 10; unallocated $0 of $145

### case_235 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-13; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_986, outcome-report_2026, secondary-report_1055, delivery_987, outcome-report_2025, secondary-report_1056
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_55@scope_442 $65 / limit ad-limit_94 $65 / sec 18.06% <= 20; unallocated $65 of $130

### case_236 — WARN
objective.idle_budget: $25 left unallocated while fundable ad_12@scope_1179 still had $25 room (plan excluded it: creative condition (ad-limit_629) not met: the requirement must be visible in the media and this ad is text-only)
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-04; 24 refs (limit 5, segment 4, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2098, outcome-report_4408, secondary-report_2147, delivery_2097, outcome-report_4406, secondary-report_2146
- Reasoning: metrics 2/2 entries match the recomputation; ad_13@scope_1179: creative condition met per inspection; creative inspections (inspect_creative_local): ad_12=no, ad_13=yes; 3 creative rec(s): ad_13 video opening 00:04–00:07.8; ad_12 placement condition text-only unit: copy and CTA
- Decision: ad_13@scope_1179 $105 / scope cap $130 / limit ad-limit_626 $105 / sec 7.84% <= 10; unallocated $25 of $130 | issues: [WARN] $25 left unallocated while fundable ad_12@scope_1179 still had $25 room (plan excluded it: creative condition (ad-limit_629) not met: the requirement must be visible in the media and this ad is text-only)

### case_237 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-11; 26 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2100, outcome-report_4412, secondary-report_2149, delivery_2101, outcome-report_4414, secondary-report_2150
- Reasoning: metrics 2/2 entries match the recomputation; ad_23@scope_1181: creative condition met per inspection; creative inspections (inspect_creative_local): ad_21=no, ad_23=yes; 3 creative rec(s): ad_23 video opening 00:04–00:10.0; ad_21 placement condition 00:00–00:06.1
- Decision: ad_23@scope_1181 $135 / scope cap $135 / limit ad-limit_674 $135 / sec 4.55% <= 8; unallocated $0 of $135

### case_238 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-10-14; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_989, outcome-report_2035, secondary-report_1058, delivery_990, outcome-report_2033, secondary-report_1059
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_97@scope_444 $130 / scope cap $130 / sec 7.25% <= 10; unallocated $0 of $130

### case_240 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-10-10; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2103, outcome-report_4418, secondary-report_2152, delivery_2104, outcome-report_4420, secondary-report_2153
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_135@scope_1184 $125 / scope cap $125 / sec 10.00% <= 12; unallocated $0 of $125

### case_241 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-20; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2108, outcome-report_5255, secondary-report_2156, delivery_2107, outcome-report_5254, secondary-report_2155
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_241; 1 proposed; ad_211@scope_1186: creative condition met per inspection; creative inspections (inspect_creative_local): ad_210=no, ad_211=yes; 2 creative rec(s): ad_210 placement condition image as served; ad_211 placement condition image as served
- Decision: ad_211@scope_1186 $140 / scope cap $140 / limit ad-limit_879 $140 / sec 5.56% <= 8; unallocated $0 of $140

### case_242 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-16; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2110, outcome-report_4433, secondary-report_2158, delivery_2111, outcome-report_4435, secondary-report_2159
- Reasoning: metrics 2/2 entries match the recomputation; ad_97@scope_1188: creative condition met per inspection; creative inspections (inspect_creative_local): ad_97=yes, ad_98=no; 2 creative rec(s): ad_97 served creative image as served; ad_98 served creative image as served
- Decision: ad_97@scope_1188 $130 / scope cap $130 / sec 7.41% <= 10; unallocated $0 of $130

### case_243 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_994, outcome-report_2043, secondary-report_1063, delivery_995, outcome-report_2045, secondary-report_1064
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_447 $155 / scope cap $155 / sec 8.00% <= 8; unallocated $0 of $155

### case_244 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-21; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_553, outcome-report_1162, secondary-report_643, delivery_552, outcome-report_1160, secondary-report_642
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_244; 0 proposed
- Decision: ad_150@scope_146 $140 / scope cap $140 / sec 6.84% <= 8; unallocated $0 of $140

### case_245 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-15; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_997, outcome-report_2052, secondary-report_1066, delivery_998, outcome-report_2051, secondary-report_1067
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_33@scope_449 $150 / scope cap $150 / limit ad-limit_743 $150 / sec 7.63% <= 10; unallocated $0 of $150

### case_246 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-08; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2113, outcome-report_5246, secondary-report_2161, delivery_2114, outcome-report_5247, secondary-report_2162
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_246; 1 proposed; ad_207@scope_1190: creative condition met per inspection; creative inspections (inspect_creative_local): ad_206=no, ad_207=yes; 3 creative rec(s): ad_207 video opening 00:02.1–00:03; ad_206 placement condition 00:00–00:02.9
- Decision: ad_207@scope_1190 $125 / scope cap $125 / limit ad-limit_856 $125 / sec 8.70% <= 12; unallocated $0 of $125

### case_247 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-27; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1000, outcome-report_2056, secondary-report_1069, delivery_1001, outcome-report_2058, secondary-report_1070
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_132@scope_451 $107 / scope cap $120 / limit ad-limit_733 $107 / sec 7.04% <= 10; unallocated $13 of $120

### case_249 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-06-05; 34 refs (delivery 6, outcome 6, segment 6, limit 5, scope 3, ad 3, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1531, outcome-report_5218, secondary-report_1600, delivery_1532, outcome-report_5219, secondary-report_1601
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_249; 1 proposed; ad_192@scope_792: creative condition met per inspection; creative inspections (inspect_creative_local): ad_192=yes, ad_193=no; 3 creative rec(s): ad_192 video opening 00:02.8–00:03.9; ad_192 placement condition 00:00–00:03.9
- Decision: ad_192@scope_792 $130 / scope cap $130 / limit ad-limit_771 $130 / sec 5.13% <= 10; unallocated $0 of $130

### case_250 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-16; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_597, outcome-report_1250, secondary-report_689, delivery_596, outcome-report_1248, secondary-report_688
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_250; 0 proposed
- Decision: ad_161@scope_175 $130 / scope cap $130 / sec 19.09% <= 20; unallocated $0 of $130

### case_251 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-08; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_687, outcome-report_1430, secondary-report_784, delivery_688, outcome-report_1432, secondary-report_785
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_251; 0 proposed
- Decision: ad_183@scope_235 $160 / scope cap $160 / sec 8.77% <= 10; unallocated $0 of $160

### case_253 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1003, outcome-report_2066, secondary-report_1072, delivery_1004, outcome-report_2064, secondary-report_1073
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_453 $145 / scope cap $145 / sec 6.25% <= 8; unallocated $0 of $145

### case_254 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-05-05; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1005, outcome-report_2070, secondary-report_1074, delivery_1006, outcome-report_2069, secondary-report_1075
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_128@scope_454 $80 / limit ad-limit_97 $80 / sec 8.11% <= 10; unallocated $80 of $160

### case_255 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-04-10; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1541, outcome-report_3240, secondary-report_1610, delivery_1542, outcome-report_3242, secondary-report_1611
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_61@scope_798 $135 / scope cap $135 / sec 9.88% <= 12; unallocated $0 of $135

### case_256 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-11-18; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1546, outcome-report_3250, secondary-report_1615, delivery_1545, outcome-report_3248, secondary-report_1614
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_86@scope_800 $60 / scope cap $60 / limit ad-limit_230 $60 / sec 7.14% <= 10; ad_86@scope_801 $35 / scope cap $35 / sec 7.41% <= 10; unallocated $25 of $120

### case_257 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-17; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2116, outcome-report_4445, secondary-report_2164, delivery_2117, outcome-report_4447, secondary-report_2165
- Reasoning: metrics 2/2 entries match the recomputation; ad_63@scope_1192: creative condition met per inspection; creative inspections (inspect_creative_local): ad_63=yes, ad_64=no; 2 creative rec(s): ad_63 served creative image as served; ad_64 served creative image as served
- Decision: ad_63@scope_1192 $140 / scope cap $140 / sec 1.67% <= 5; unallocated $0 of $140

### case_258 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-22; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1548, outcome-report_3255, secondary-report_1617, delivery_1549, outcome-report_3257, secondary-report_1618
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_108@scope_802 $70 / scope cap $70 / limit ad-limit_233 $70 / sec 0.00% <= 2; ad_108@scope_803 $35 / scope cap $35 / sec 0.00% <= 2; unallocated $35 of $140

### case_260 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1010, outcome-report_2082, secondary-report_1079, delivery_1011, outcome-report_2081, secondary-report_1080
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_47@scope_457 $60 / scope cap $120 / limit ad-limit_98 $60 / sec 5.31% <= 8; unallocated $60 of $120

### case_261 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-28; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1551, outcome-report_3262, secondary-report_1620, delivery_1552, outcome-report_3264, secondary-report_1621
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_05@scope_804 $60 / scope cap $60 / limit ad-limit_235 $60 / sec 9.38% <= 12; ad_05@scope_805 $35 / scope cap $35 / sec 9.73% <= 12; unallocated $25 of $120

### case_263 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1013, outcome-report_2090, secondary-report_1082, delivery_1014, outcome-report_2089, secondary-report_1083
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_61@scope_459 $67 / limit ad-limit_99 $67 / sec 10.11% <= 12; unallocated $68 of $135

### case_264 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-02-18; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2400, outcome-report_5036, secondary-report_2411, delivery_2401, outcome-report_5038, secondary-report_2412
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_24@scope_1400 $80 / scope cap $115 / limit ad-limit_526 $80 / sec 4.60% <= 8; ad_25@scope_1401 $60 / scope cap $140 / limit ad-limit_527 $60 / sec 5.68% <= 8; unallocated $0 of $140

### case_265 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1558, outcome-report_3278, secondary-report_1627, delivery_1557, outcome-report_3276, secondary-report_1626
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_33@scope_808 $75 / scope cap $75 / limit ad-limit_239 $75 / sec 7.55% <= 10; ad_34@scope_809 $35 / scope cap $35 / sec 7.76% <= 10; unallocated $40 of $150

### case_266 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1560, outcome-report_3283, secondary-report_1629, delivery_1561, outcome-report_3285, secondary-report_1630
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_54@scope_810 $65 / scope cap $65 / limit ad-limit_240 $65 / sec 17.97% <= 20; ad_55@scope_811 $35 / scope cap $35 / sec 17.71% <= 20; unallocated $30 of $130

### case_267 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-21; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2119, outcome-report_4451, secondary-report_2167, delivery_2120, outcome-report_4453, secondary-report_2168
- Reasoning: metrics 2/2 entries match the recomputation; ad_47@scope_1194: creative condition met per inspection; creative inspections (inspect_creative_local): ad_46=no, ad_47=yes; 2 creative rec(s): ad_46 served creative image as served; ad_47 served creative image as served
- Decision: ad_47@scope_1194 $120 / scope cap $120 / sec 6.12% <= 8; unallocated $0 of $120

### case_268 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-13; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2122, outcome-report_5238, secondary-report_2170, delivery_2123, outcome-report_5239, secondary-report_2171
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_268; 1 proposed; ad_202@scope_1196: creative condition met per inspection; creative inspections (inspect_creative_local): ad_202=yes, ad_203=no; 3 creative rec(s): ad_202 video opening 00:05.2–00:06.2; ad_202 placement condition 00:02.7–00:06.2
- Decision: ad_202@scope_1196 $130 / scope cap $130 / limit ad-limit_831 $130 / sec 8.20% <= 12; unallocated $0 of $130

### case_270 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-07-25; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1564, outcome-report_3292, secondary-report_1633, delivery_1563, outcome-report_3290, secondary-report_1632
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_102@scope_812 $135 / scope cap $135 / sec 5.08% <= 8; unallocated $0 of $135

### case_272 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1019, outcome-report_2105, secondary-report_1088, delivery_1020, outcome-report_2104, secondary-report_1089
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_463 $125 / scope cap $125 / sec 4.17% <= 6; unallocated $0 of $125

### case_273 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-12-20; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2125, outcome-report_4463, secondary-report_2173, delivery_2126, outcome-report_4465, secondary-report_2174
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_1199 $125 / scope cap $125 / sec 4.44% <= 8; unallocated $0 of $125

### case_274 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-01-31; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2129, outcome-report_4472, secondary-report_2176, delivery_2130, outcome-report_4474, secondary-report_2177
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_1202 $120 / scope cap $120 / sec 9.09% <= 12; unallocated $0 of $120

### case_275 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_719, outcome-report_1494, secondary-report_816, delivery_720, outcome-report_1496, secondary-report_817
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_257 $130 / scope cap $130 / sec 13.64% <= 18; unallocated $25 of $155

### case_276 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-21; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2133, outcome-report_4480, secondary-report_2179, delivery_2134, outcome-report_4482, secondary-report_2180
- Reasoning: metrics 2/2 entries match the recomputation; ad_46@scope_1204: creative condition met per inspection; creative inspections (inspect_creative_local): ad_46=yes, ad_47=no; 2 creative rec(s): ad_46 served creative image as served; ad_47 served creative image as served
- Decision: ad_46@scope_1204 $120 / scope cap $120 / sec 5.00% <= 8; unallocated $0 of $120

### case_277 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-11-15; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2136, outcome-report_4486, secondary-report_2182, delivery_2137, outcome-report_4488, secondary-report_2183
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_1207 $130 / scope cap $130 / sec 10.53% <= 12; unallocated $0 of $130

### case_281 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-06; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1028, outcome-report_2125, secondary-report_1097, delivery_1029, outcome-report_2123, secondary-report_1098
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_136@scope_469 $62 / limit ad-limit_100 $62 / sec 10.47% <= 12; unallocated $63 of $125

### case_282 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-15; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1031, outcome-report_2130, secondary-report_1100, delivery_1032, outcome-report_2132, secondary-report_1101
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_34@scope_471 $150 / scope cap $150 / limit ad-limit_748 $150 / sec 7.25% <= 10; unallocated $0 of $150

### case_283 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-28; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2140, outcome-report_4494, secondary-report_2185, delivery_2141, outcome-report_4496, secondary-report_2186
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_41@scope_1210 $160 / scope cap $160 / sec 7.69% <= 10; unallocated $0 of $160

### case_285 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-06-21; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2144, outcome-report_4503, secondary-report_2188, delivery_2145, outcome-report_4505, secondary-report_2189
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_1213 $155 / scope cap $155 / sec 4.55% <= 8; unallocated $0 of $155

### case_287 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-05-23; 15 refs (scope 4, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2148, outcome-report_4511, secondary-report_2191, delivery_2149, outcome-report_4513, secondary-report_2192
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_1216 $150 / scope cap $150 / sec 7.50% <= 10; unallocated $0 of $150

### case_288 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-03-15; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2152, outcome-report_4520, secondary-report_2194, delivery_2153, outcome-report_4522, secondary-report_2195
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_28@scope_1220 $145 / scope cap $145 / sec 6.67% <= 10; unallocated $0 of $145

### case_289 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-10-09; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1576, outcome-report_3317, secondary-report_1645, delivery_1577, outcome-report_3319, secondary-report_1646
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_136@scope_822 $125 / scope cap $125 / sec 9.41% <= 12; unallocated $0 of $125

### case_290 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-06; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1582, outcome-report_3329, secondary-report_1651, delivery_1583, outcome-report_3331, secondary-report_1652
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_128@scope_825 $80 / scope cap $160 / limit ad-limit_255 $80 / sec 7.59% <= 10; unallocated $80 of $160

### case_291 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-07; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1037, outcome-report_2143, secondary-report_1106, delivery_1038, outcome-report_2145, secondary-report_1107
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_128@scope_475 $160 / scope cap $160 / limit ad-limit_763 $160 / sec 7.46% <= 10; unallocated $0 of $160

### case_293 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-06-02; 18 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, segment 2, case 1, brief 1, limit 1); e.g. delivery_758, outcome-report_1515, secondary-report_827, delivery_756, outcome-report_1511, secondary-report_825
- Reasoning: metrics 3/3 entries match the recomputation; 1 creative rec(s): ad_13 video opening 00:03–00:04
- Decision: ad_13@scope_291 $62 / scope cap $80 / limit ad-limit_16 $62 / sec 8.00% <= 10; ad_12@scope_292 $58 / scope cap $64 / sec 8.33% <= 10; unallocated $0 of $120

### case_294 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-14; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_559, outcome-report_1174, secondary-report_649, delivery_558, outcome-report_1172, secondary-report_648
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_294; 0 proposed
- Decision: ad_152@scope_150 $145 / scope cap $145 / sec 8.66% <= 10; unallocated $0 of $145

### case_295 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-01-30; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1586, outcome-report_3337, secondary-report_1655, delivery_1587, outcome-report_3339, secondary-report_1656
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_828 $120 / scope cap $120 / sec 9.24% <= 12; unallocated $0 of $120

### case_296 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-06-17; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2402, outcome-report_5040, secondary-report_2413, delivery_2403, outcome-report_5042, secondary-report_2414
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_124@scope_1402 $155 / scope cap $155 / sec 4.17% <= 8; unallocated $0 of $155

### case_297 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-05-08; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1592, outcome-report_3349, secondary-report_1661, delivery_1593, outcome-report_3351, secondary-report_1662
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_127@scope_831 $160 / scope cap $160 / sec 8.21% <= 10; unallocated $0 of $160

### case_298 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-05-13; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1040, outcome-report_2152, secondary-report_1109, delivery_1041, outcome-report_2151, secondary-report_1110
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_34@scope_477 $75 / limit ad-limit_101 $75 / sec 8.00% <= 10; unallocated $75 of $150

### case_299 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-10; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1042, outcome-report_2155, secondary-report_1111, delivery_1043, outcome-report_2157, secondary-report_1112
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_135@scope_478 $125 / scope cap $125 / sec 12.00% <= 12; unallocated $0 of $125

### case_300 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-25; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2156, outcome-report_4529, secondary-report_2197, delivery_2157, outcome-report_4531, secondary-report_2198
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_107@scope_1223 $140 / scope cap $140 / sec 0.00% <= 2; unallocated $0 of $140

### case_302 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-17; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_678, outcome-report_1412, secondary-report_773, delivery_679, outcome-report_1414, secondary-report_774
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_302; 0 proposed
- Decision: ad_117@scope_229 $150 / scope cap $150 / sec 9.32% <= 10; unallocated $0 of $150

### case_303 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-15; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2160, outcome-report_4538, secondary-report_2200, delivery_2161, outcome-report_4540, secondary-report_2201
- Reasoning: metrics 2/2 entries match the recomputation; ad_33@scope_1225: creative condition met per inspection; creative inspections (inspect_creative_local): ad_33=yes, ad_34=no; 2 creative rec(s): ad_33 placement condition image as served — 8-image gallery; ad_34 placement condition image as served
- Decision: ad_33@scope_1225 $150 / scope cap $150 / limit ad-limit_668 $150 / sec 8.00% <= 10; unallocated $0 of $150

### case_304 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-19; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2163, outcome-report_4544, secondary-report_2203, delivery_2164, outcome-report_4546, secondary-report_2204
- Reasoning: metrics 2/2 entries match the recomputation; ad_124@scope_1227: creative condition met per inspection; creative inspections (inspect_creative_local): ad_123=no, ad_124=yes; 2 creative rec(s): ad_123 served creative image as served; ad_124 served creative image as served
- Decision: ad_124@scope_1227 $155 / scope cap $155 / sec 4.84% <= 8; unallocated $0 of $155

### case_305 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-29; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2167, outcome-report_5259, secondary-report_2207, delivery_2166, outcome-report_5258, secondary-report_2206
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_305; 1 proposed; ad_213@scope_1229: creative condition met per inspection; creative inspections (inspect_creative_local): ad_212=no, ad_213=yes; 2 creative rec(s): ad_212 demonstration-only tilt visual / written anchoring safety headline image 1: tipping dresser demonstration with open drawers and no headline text visible; ad_213 written anchoring safety headline and model-check caption with non-tilt visual image 1: 'Anchoring furniture keeps homes safer' + copy "Check your dresser model before you request IKEA’s free wall-anchoring kit."
- Decision: ad_213@scope_1229 $120 / scope cap $120 / limit ad-limit_891 $120 / sec 8.82% <= 12; unallocated $0 of $120

### case_306 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-09-19; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2169, outcome-report_4556, secondary-report_2209, delivery_2170, outcome-report_4558, secondary-report_2210
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_63@scope_1232 $140 / scope cap $140 / sec 2.56% <= 5; unallocated $0 of $140

### case_307 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-26; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1045, outcome-report_2161, secondary-report_1114, delivery_1046, outcome-report_2163, secondary-report_1115
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_42@scope_480 $151 / scope cap $160 / limit ad-limit_718 $151 / sec 7.41% <= 10; unallocated $9 of $160

### case_308 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-27; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1048, outcome-report_2171, secondary-report_1117, delivery_1049, outcome-report_2170, secondary-report_1118
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_482 $112 / scope cap $120 / limit ad-limit_734 $112 / sec 7.92% <= 10; unallocated $8 of $120

### case_309 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-08; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1051, outcome-report_2175, secondary-report_1120, delivery_1052, outcome-report_2177, secondary-report_1121
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_38@scope_484 $155 / scope cap $155 / sec 6.00% <= 8; unallocated $0 of $155

### case_311 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-08-25; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1054, outcome-report_2183, secondary-report_1123, delivery_1055, outcome-report_2182, secondary-report_1124
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_132@scope_486 $60 / scope cap $120 / limit ad-limit_102 $60 / sec 8.14% <= 10; unallocated $60 of $120

### case_312 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1602, outcome-report_3369, secondary-report_1671, delivery_1603, outcome-report_3371, secondary-report_1672
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_838 $145 / limit ad-limit_269 $145 / sec 5.56% <= 8; unallocated $0 of $145

### case_313 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-01; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2404, outcome-report_5044, secondary-report_2415, delivery_2406, outcome-report_5048, secondary-report_2417
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_81@scope_1403 $95 / scope cap $160 / limit ad-limit_530 $95 / sec 6.67% <= 10; ad_82@scope_1404 $65 / scope cap $100 / limit ad-limit_531 $90 / sec 7.89% <= 10; unallocated $0 of $160

### case_314 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-11-15; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2173, outcome-report_4564, secondary-report_2212, delivery_2174, outcome-report_4566, secondary-report_2213
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_1235 $130 / scope cap $130 / sec 10.53% <= 12; unallocated $0 of $130

### case_315 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-07-14; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1056, outcome-report_2189, secondary-report_1125, delivery_1057, outcome-report_2187, secondary-report_1126
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_117@scope_487 $150 / scope cap $150 / sec 7.14% <= 10; unallocated $0 of $150

### case_316 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 4 scopes (3 eligible); 4 ad×scope retrieved at 2026-02-21; 18 refs (scope 4, delivery 4, outcome 4, secondary 3, case 1, brief 1, ad 1); e.g. delivery_1604, outcome-report_3373, secondary-report_1673, delivery_1605, outcome-report_3375, secondary-report_1674
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_25@scope_843 $140 / scope cap $140 / sec 5.00% <= 8; unallocated $0 of $140

### case_317 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-14; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_556, outcome-report_1168, secondary-report_646, delivery_555, outcome-report_1166, secondary-report_645
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_317; 0 proposed
- Decision: ad_151@scope_148 $145 / scope cap $145 / sec 8.73% <= 10; unallocated $0 of $145

### case_318 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_568, outcome-report_1192, secondary-report_659, delivery_567, outcome-report_1190, secondary-report_658
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_318; 0 proposed
- Decision: ad_154@scope_156 $155 / scope cap $155 / sec 6.90% <= 8; unallocated $0 of $155

### case_319 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-11-04; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2409, outcome-report_5054, secondary-report_2420, delivery_2407, outcome-report_5050, secondary-report_2418
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_37@scope_1405 $92 / scope cap $155 / limit ad-limit_534 $92 / sec 6.25% <= 8; ad_38@scope_1406 $63 / limit ad-limit_535 $88 / sec 5.59% <= 8; unallocated $0 of $155

### case_320 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2410, outcome-report_5056, secondary-report_2421, delivery_2412, outcome-report_5060, secondary-report_2423
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_117@scope_1407 $55 / limit ad-limit_538 $55 / sec 6.45% <= 10; ad_118@scope_1408 $85 / scope cap $130 / limit ad-limit_539 $85 / sec 6.67% <= 10; unallocated $10 of $150

### case_322 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1059, outcome-report_2193, secondary-report_1128, delivery_1058, outcome-report_2191, secondary-report_1127
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_102@scope_488 $135 / scope cap $135 / sec 8.00% <= 8; unallocated $0 of $135

### case_323 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-29; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1061, outcome-report_5211, secondary-report_1130, delivery_1062, outcome-report_2199, secondary-report_1131
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_490 $120 / scope cap $120 / sec 9.30% <= 12; unallocated $0 of $120

### case_325 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-08-23; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2177, outcome-report_4573, secondary-report_2215, delivery_2178, outcome-report_4575, secondary-report_2216
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_46@scope_1238 $120 / scope cap $120 / sec 4.08% <= 8; unallocated $0 of $120

### case_326 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-09; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2181, outcome-report_4582, secondary-report_2218, delivery_2182, outcome-report_4584, secondary-report_2219
- Reasoning: metrics 2/2 entries match the recomputation; ad_61@scope_1240: creative condition met per inspection; creative inspections (inspect_creative_local): ad_58=no, ad_61=yes; 2 creative rec(s): ad_58 served creative text-only unit: copy and CTA; ad_61 served creative text-only unit: copy and CTA
- Decision: ad_61@scope_1240 $135 / scope cap $135 / sec 8.20% <= 12; unallocated $0 of $135

### case_327 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-17; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1064, outcome-report_2206, secondary-report_1133, delivery_1065, outcome-report_2205, secondary-report_1134
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_86@scope_492 $60 / scope cap $120 / limit ad-limit_104 $60 / sec 8.22% <= 10; unallocated $60 of $120

### case_328 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2413, outcome-report_5062, secondary-report_2424, delivery_2415, outcome-report_5066, secondary-report_2426
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_117@scope_1409 $90 / limit ad-limit_542 $90 / sec 6.45% <= 10; ad_118@scope_1410 $60 / scope cap $130 / limit ad-limit_543 $85 / sec 6.67% <= 10; unallocated $0 of $150

### case_329 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-21; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1066, outcome-report_2209, secondary-report_1135, delivery_1067, outcome-report_2211, secondary-report_1136
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_493 $150 / scope cap $150 / sec 8.00% <= 10; unallocated $0 of $150

### case_330 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-10; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1613, outcome-report_3392, secondary-report_1682, delivery_1614, outcome-report_3394, secondary-report_1683
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_21@scope_848 $67 / scope cap $67 / limit ad-limit_278 $67 / sec 4.08% <= 8; ad_23@scope_849 $35 / scope cap $35 / sec 6.12% <= 8; unallocated $33 of $135

### case_331 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2184, outcome-report_4588, secondary-report_2221, delivery_2185, outcome-report_4590, secondary-report_2222
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_85@scope_1243 $120 / scope cap $120 / sec 6.25% <= 10; unallocated $0 of $120

### case_332 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-19; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2416, outcome-report_5068, secondary-report_2427, delivery_2417, outcome-report_5070, secondary-report_2428
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_46@scope_1411 $70 / scope cap $120 / limit ad-limit_546 $70 / sec 3.03% <= 8; ad_47@scope_1412 $35 / scope cap $85 / limit ad-limit_547 $50 / sec 5.26% <= 8; unallocated $15 of $120

### case_333 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-19; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2418, outcome-report_5072, secondary-report_2429, delivery_2419, outcome-report_5074, secondary-report_2430
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_72@scope_1413 $85 / limit ad-limit_550 $85 / sec 8.00% <= 10; ad_71@scope_1414 $50 / scope cap $150 / limit ad-limit_551 $65 / sec 9.09% <= 10; unallocated $15 of $150

### case_334 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-10; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1616, outcome-report_3399, secondary-report_1685, delivery_1617, outcome-report_3401, secondary-report_1686
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_23@scope_850 $67 / scope cap $67 / limit ad-limit_281 $67 / sec 5.26% <= 8; ad_23@scope_851 $35 / scope cap $35 / sec 6.12% <= 8; unallocated $33 of $135

### case_335 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-14; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1619, outcome-report_3406, secondary-report_1688, delivery_1620, outcome-report_3408, secondary-report_1689
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_34@scope_853 $75 / scope cap $150 / limit ad-limit_285 $75 / sec 7.14% <= 10; unallocated $75 of $150

### case_336 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-09-19; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2188, outcome-report_4597, secondary-report_2224, delivery_2189, outcome-report_4599, secondary-report_2225
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_63@scope_1246 $140 / scope cap $140 / sec 2.56% <= 5; unallocated $0 of $140

### case_337 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-21; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_550, outcome-report_1156, secondary-report_640, delivery_549, outcome-report_1154, secondary-report_639
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_337; 0 proposed
- Decision: ad_149@scope_144 $140 / scope cap $140 / sec 7.26% <= 8; unallocated $0 of $140

### case_339 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1072, outcome-report_2223, secondary-report_1141, delivery_1073, outcome-report_2225, secondary-report_1142
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_498 $125 / scope cap $125 / sec 5.34% <= 8; unallocated $0 of $125

### case_340 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-02-07; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1621, outcome-report_3410, secondary-report_1690, delivery_1622, outcome-report_3412, secondary-report_1691
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_113@scope_854 $145 / scope cap $145 / sec 6.45% <= 10; unallocated $0 of $145

### case_342 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-07-25; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1631, outcome-report_3431, secondary-report_1700, delivery_1630, outcome-report_3429, secondary-report_1699
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_101@scope_860 $135 / scope cap $135 / sec 5.58% <= 8; unallocated $0 of $135

### case_343 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-03; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1075, outcome-report_2230, secondary-report_1144, delivery_1076, outcome-report_2232, secondary-report_1145
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_82@scope_500 $160 / scope cap $160 / limit ad-limit_757 $160 / sec 7.23% <= 10; unallocated $0 of $160

### case_346 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-25; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1081, outcome-report_2244, secondary-report_1150, delivery_1082, outcome-report_2246, secondary-report_1151
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_93@scope_504 $125 / scope cap $125 / limit ad-limit_754 $125 / sec 7.00% <= 10; unallocated $0 of $125

### case_347 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_571, outcome-report_1198, secondary-report_662, delivery_570, outcome-report_1196, secondary-report_661
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_347; 0 proposed
- Decision: ad_155@scope_158 $155 / scope cap $155 / sec 6.80% <= 8; unallocated $0 of $155

### case_348 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-05-13; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1084, outcome-report_2254, secondary-report_1153, delivery_1085, outcome-report_2252, secondary-report_1154
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_33@scope_506 $150 / sec 7.41% <= 10; unallocated $0 of $150

### case_349 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1086, outcome-report_2256, secondary-report_2501, delivery_1087, outcome-report_2258, secondary-report_2502
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_25@scope_507 $140 / scope cap $140 / sec 80.00% >= 80; unallocated $0 of $140

### case_350 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-07-05; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2192, outcome-report_4606, secondary-report_2227, delivery_2193, outcome-report_4608, secondary-report_2228
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_1249 $160 / scope cap $160 / sec 6.25% <= 10; unallocated $0 of $160

### case_351 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-07; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1641, outcome-report_3452, secondary-report_1710, delivery_1642, outcome-report_3454, secondary-report_1711
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_38@scope_865 $155 / scope cap $155 / sec 6.06% <= 8; unallocated $0 of $155

### case_352 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-11; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_768, outcome-report_1535, secondary-report_837, delivery_770, outcome-report_1539, secondary-report_839
- Reasoning: metrics 3/3 entries match the recomputation; priced test $64 vs available $71, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_28@scope_299 $69 / scope cap $114 / limit ad-limit_28 $69 / sec 7.55% <= 10; ad_29@scope_300 $75 / scope cap $75 / sec 7.84% <= 10; unallocated $71 of $215

### case_353 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-22; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1645, outcome-report_3460, secondary-report_1714, delivery_1646, outcome-report_3462, secondary-report_1715
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_107@scope_867 $70 / scope cap $70 / limit ad-limit_290 $70 / sec 0.00% <= 2; ad_108@scope_868 $35 / scope cap $35 / sec 0.00% <= 2; unallocated $35 of $140

### case_354 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-01-17; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2196, outcome-report_4614, secondary-report_2230, delivery_2197, outcome-report_4616, secondary-report_2231
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_54@scope_1252 $130 / scope cap $130 / sec 18.42% <= 20; unallocated $0 of $130

### case_355 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-14; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_707, outcome-report_1470, secondary-report_805, delivery_708, delivery_709, outcome-report_1472
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_355; 1 proposed
- Decision: ad_187@scope_248 $130 / scope cap $130 / sec 10.48% <= 12; unallocated $0 of $130

### case_358 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-13; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1089, outcome-report_2263, secondary-report_2520, delivery_1090, outcome-report_2265, secondary-report_2521
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_140@scope_509 $130 / scope cap $130 / sec 84.44% >= 82; unallocated $0 of $130

### case_359 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2200, outcome-report_4622, secondary-report_2233, delivery_2201, outcome-report_4624, secondary-report_2234
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_117@scope_1255 $150 / scope cap $150 / sec 8.33% <= 10; unallocated $0 of $150

### case_360 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1092, outcome-report_2270, secondary-report_1161, delivery_1093, outcome-report_2272, secondary-report_1162
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_68@scope_511 $145 / sec 6.00% <= 8; unallocated $0 of $145

### case_361 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1095, outcome-report_2276, secondary-report_1164, delivery_1096, outcome-report_2278, secondary-report_1165
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_85@scope_513 $120 / scope cap $120 / sec 10.00% <= 10; unallocated $0 of $120

### case_362 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-07; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1656, outcome-report_3483, secondary-report_1725, delivery_1657, outcome-report_3485, secondary-report_1726
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_874 $155 / scope cap $155 / sec 5.67% <= 8; unallocated $0 of $155

### case_364 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-06-21; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2204, outcome-report_4631, secondary-report_2236, delivery_2205, outcome-report_4633, secondary-report_2237
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_1258 $155 / scope cap $155 / sec 4.55% <= 8; unallocated $0 of $155

### case_365 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-06; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1662, outcome-report_3495, secondary-report_1731, delivery_1663, outcome-report_3497, secondary-report_1732
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_127@scope_877 $160 / scope cap $160 / limit ad-limit_297 $160 / sec 6.38% <= 10; unallocated $0 of $160

### case_366 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-11; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1101, outcome-report_2291, secondary-report_1170, delivery_1102, outcome-report_2290, secondary-report_1171
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_29@scope_517 $72 / limit ad-limit_106 $72 / sec 7.55% <= 10; unallocated $73 of $145

### case_367 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-06-03; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1664, outcome-report_3499, secondary-report_1733, delivery_1665, outcome-report_3501, secondary-report_1734
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_12@scope_880 $65 / scope cap $130 / limit ad-limit_303 $65 / sec 6.45% <= 10; unallocated $65 of $130

### case_370 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-03-25; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1668, outcome-report_3507, secondary-report_1737, delivery_1669, outcome-report_3509, secondary-report_1738
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_42@scope_884 $80 / limit ad-limit_311 $80 / sec 4.88% <= 10; unallocated $80 of $160

### case_371 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2208, outcome-report_4640, secondary-report_2239, delivery_2209, outcome-report_4642, secondary-report_2240
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_75@scope_1261 $155 / scope cap $155 / sec 14.29% <= 18; unallocated $0 of $155

### case_372 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-07-17; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1672, outcome-report_3515, secondary-report_1741, delivery_1673, outcome-report_3517, secondary-report_1742
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_118@scope_886 $150 / scope cap $150 / sec 6.00% <= 10; unallocated $0 of $150

### case_374 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-13; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_777, outcome-report_1553, secondary-report_846, delivery_779, outcome-report_1557, secondary-report_848
- Reasoning: metrics 3/3 entries match the recomputation; priced test $56 vs available $37, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_33@scope_305 $88 / scope cap $106 / limit ad-limit_37 $88 / sec 6.38% <= 10; ad_34@scope_306 $82 / scope cap $82 / sec 6.82% <= 10; unallocated $37 of $207

### case_375 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-02-04; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2420, outcome-report_5076, secondary-report_2431, delivery_2421, outcome-report_5078, secondary-report_2432
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_113@scope_1415 $82 / scope cap $110 / limit ad-limit_554 $82 / sec 7.69% <= 10; ad_114@scope_1416 $48 / scope cap $90 / limit ad-limit_555 $63 / sec 7.45% <= 10; unallocated $15 of $145

### case_376 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-23; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2213, outcome-report_5243, secondary-report_2243, delivery_2212, outcome-report_5242, secondary-report_2242
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_376; 1 proposed; creative inspections (inspect_creative_local): ad_204=no, ad_205=yes; 3 creative rec(s): ad_205 video opening 00:24.4–00:25.8; ad_204 placement condition 00:20.7–00:24.5
- Decision: ad_205@scope_1263 $140 / scope cap $140 / limit ad-limit_843 $140 / sec 0.00% <= 2; unallocated $0 of $140

### case_377 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-06; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2216, outcome-report_4657, secondary-report_2246, delivery_2215, outcome-report_4655, secondary-report_2245
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_13@scope_1266 $130 / scope cap $130 / sec 6.52% <= 10; unallocated $0 of $130

### case_378 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-25; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_657, outcome-report_1370, secondary-report_752, delivery_658, outcome-report_1372, secondary-report_753
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_378; 0 proposed
- Decision: ad_175@scope_215 $135 / scope cap $135 / sec 7.41% <= 8; unallocated $0 of $135

### case_379 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-08; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2219, outcome-report_5248, secondary-report_2248, delivery_2220, outcome-report_5249, secondary-report_2249
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_379; 1 proposed; ad_207@scope_1268: creative condition met per inspection; creative inspections (inspect_creative_local): ad_206=no, ad_207=yes; 3 creative rec(s): ad_207 video opening 00:02.1–00:03; ad_206 video opening shot 00:00–00:02.9
- Decision: ad_207@scope_1268 $125 / scope cap $125 / limit ad-limit_862 $125 / sec 8.70% <= 12; unallocated $0 of $125

### case_380 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-11; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1107, outcome-report_2306, secondary-report_2513, delivery_1108, outcome-report_2305, secondary-report_2514
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_21@scope_521 $135 / scope cap $135 / sec 88.33% >= 85; unallocated $0 of $135

### case_382 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-23; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1113, outcome-report_2320, secondary-report_2522, delivery_1114, outcome-report_2319, secondary-report_2523
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_107@scope_525 $140 / scope cap $140 / sec 95.00% >= 95; unallocated $0 of $140

### case_383 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-17; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2422, outcome-report_5080, secondary-report_2433, delivery_2423, outcome-report_5082, secondary-report_2434
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_85@scope_1417 $70 / scope cap $120 / limit ad-limit_558 $70 / sec 7.97% <= 10; ad_86@scope_1418 $50 / scope cap $120 / limit ad-limit_559 $50 / sec 7.79% <= 10; unallocated $0 of $120

### case_384 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-27; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2222, outcome-report_4670, secondary-report_2251, delivery_2223, outcome-report_4672, secondary-report_2252
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_92@scope_1271 $125 / scope cap $125 / sec 6.25% <= 10; unallocated $0 of $125

### case_385 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-15; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1679, outcome-report_3530, secondary-report_1748, delivery_1680, outcome-report_3532, secondary-report_1749
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_98@scope_891 $65 / scope cap $115 / limit ad-limit_317 $65 / sec 6.45% <= 10; unallocated $65 of $130

### case_386 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-21; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2424, outcome-report_5084, secondary-report_2435, delivery_2425, outcome-report_5086, secondary-report_2436
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_107@scope_1419 $80 / limit ad-limit_562 $80 / sec 0.00% <= 2; ad_108@scope_1420 $60 / limit ad-limit_563 $60 / sec 0.00% <= 2; unallocated $0 of $140

### case_387 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-07-04; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1681, outcome-report_3534, secondary-report_1750, delivery_1682, outcome-report_3536, secondary-report_1751
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_892 $160 / scope cap $160 / sec 7.27% <= 10; unallocated $0 of $160

### case_388 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-19; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2226, outcome-report_5266, secondary-report_2254, delivery_2227, outcome-report_5267, secondary-report_2255
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_388; 1 proposed; ad_216@scope_1273: creative condition met per inspection; creative inspections (inspect_creative_local): ad_216=yes, ad_217=no; 2 creative rec(s): ad_216 placement condition image as served; ad_217 placement condition image as served
- Decision: ad_216@scope_1273 $120 / scope cap $120 / limit ad-limit_915 $120 / sec 7.46% <= 10; unallocated $0 of $120

### case_389 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-15; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1116, outcome-report_2327, secondary-report_2509, delivery_1117, outcome-report_2326, secondary-report_2510
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_54@scope_527 $130 / scope cap $130 / sec 75.00% >= 75; unallocated $0 of $130

### case_390 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-07-14; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1119, outcome-report_2333, secondary-report_1188, delivery_1120, outcome-report_2332, secondary-report_1189
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_118@scope_529 $75 / scope cap $150 / limit ad-limit_107 $75 / sec 8.00% <= 10; unallocated $75 of $150

### case_391 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-03; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2230, outcome-report_5275, secondary-report_2258, delivery_2229, outcome-report_5274, secondary-report_2257
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_391; 1 proposed; creative inspections (inspect_creative_local): ad_220=no, ad_221=yes; 3 creative rec(s): ad_221 video opening 00:08.9–00:10.5; ad_220 placement condition 00:04.9–00:10.5
- Decision: ad_221@scope_1275 $160 / scope cap $160 / limit ad-limit_939 $160 / sec 6.38% <= 10; unallocated $0 of $160

### case_392 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-02-18; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2426, outcome-report_5088, secondary-report_2437, delivery_2427, outcome-report_5090, secondary-report_2438
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_24@scope_1421 $80 / scope cap $115 / limit ad-limit_566 $80 / sec 4.60% <= 8; ad_25@scope_1422 $45 / scope cap $140 / limit ad-limit_567 $60 / sec 5.68% <= 8; unallocated $15 of $140

### case_393 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-30; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_526, outcome-report_1108, secondary-report_615, delivery_527, outcome-report_1110, secondary-report_616
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_393; 0 proposed
- Decision: ad_144@scope_129 $120 / scope cap $120 / sec 10.89% <= 12; unallocated $0 of $120

### case_394 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-06-05; 34 refs (delivery 6, outcome 6, segment 6, limit 5, scope 3, ad 3, secondary 2, case 1, brief 1, ab 1); e.g. delivery_1689, outcome-report_5220, secondary-report_1758, delivery_1690, outcome-report_5221, secondary-report_1759
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_394; 1 proposed; ad_193@scope_896: creative condition met per inspection; creative inspections (inspect_creative_local): ad_192=no, ad_193=yes; 3 creative rec(s): ad_193 video opening 00:07.1–00:10.0; ad_192 placement condition 00:00–00:03.9
- Decision: ad_193@scope_896 $130 / scope cap $130 / limit ad-limit_778 $130 / sec 6.54% <= 10; unallocated $0 of $130

### case_395 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-21; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1121, outcome-report_2336, secondary-report_1190, delivery_1122, outcome-report_2338, secondary-report_1191
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_86@scope_530 $120 / scope cap $120 / sec 8.00% <= 10; unallocated $0 of $120

### case_396 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-08-20; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1693, outcome-report_3558, secondary-report_1762, delivery_1694, outcome-report_3560, secondary-report_1763
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_46@scope_898 $60 / scope cap $60 / limit ad-limit_318 $60 / sec 6.06% <= 8; ad_47@scope_899 $35 / scope cap $35 / sec 4.84% <= 8; unallocated $25 of $120

### case_397 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-07; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2232, outcome-report_5252, secondary-report_2260, delivery_2233, outcome-report_5253, secondary-report_2261
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_397; 1 proposed; ad_209@scope_1277: creative condition met per inspection; creative inspections (inspect_creative_local): ad_208=no, ad_209=yes; 3 creative rec(s): ad_209 video opening 00:02.2–00:03.1; ad_208 placement condition 00:00–00:03.1
- Decision: ad_209@scope_1277 $160 / scope cap $160 / limit ad-limit_874 $160 / sec 7.41% <= 10; unallocated $0 of $160

### case_398 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-07; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1696, outcome-report_3565, secondary-report_1765, delivery_1697, outcome-report_3567, secondary-report_1766
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_135@scope_900 $125 / limit ad-limit_321 $125 / sec 9.72% <= 12; unallocated $0 of $125

### case_399 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_684, outcome-report_1424, secondary-report_780, delivery_685, outcome-report_1426, secondary-report_781
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_399; 0 proposed
- Decision: ad_123@scope_233 $155 / scope cap $155 / sec 6.61% <= 8; unallocated $0 of $155

### case_400 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-20; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1698, outcome-report_3569, secondary-report_1767, delivery_1699, outcome-report_3571, secondary-report_1768
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_46@scope_902 $120 / limit ad-limit_325 $120 / sec 5.56% <= 8; unallocated $0 of $120

### case_401 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-19; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2428, outcome-report_5092, secondary-report_2439, delivery_2429, outcome-report_5094, secondary-report_2440
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_46@scope_1423 $70 / scope cap $120 / limit ad-limit_570 $70 / sec 3.03% <= 8; ad_47@scope_1424 $50 / scope cap $85 / limit ad-limit_571 $50 / sec 5.26% <= 8; unallocated $0 of $120

### case_402 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-16; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2430, outcome-report_5096, secondary-report_2441, delivery_2432, outcome-report_5100, secondary-report_2443
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_67@scope_1425 $52 / scope cap $145 / limit ad-limit_574 $52 / sec 5.33% <= 8; ad_68@scope_1426 $83 / scope cap $145 / limit ad-limit_575 $83 / sec 4.88% <= 8; unallocated $10 of $145

### case_404 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-16; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2433, outcome-report_5102, secondary-report_2444, delivery_2435, outcome-report_5106, secondary-report_2446
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_67@scope_1427 $87 / scope cap $145 / limit ad-limit_578 $87 / sec 5.33% <= 8; ad_68@scope_1428 $58 / scope cap $145 / limit ad-limit_579 $83 / sec 4.88% <= 8; unallocated $0 of $145

### case_406 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-04; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1127, outcome-report_2350, secondary-report_1196, delivery_1128, outcome-report_2349, secondary-report_1197
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_114@scope_534 $72 / scope cap $145 / limit ad-limit_108 $72 / sec 7.48% <= 10; unallocated $73 of $145

### case_407 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2235, outcome-report_4697, secondary-report_2263, delivery_2236, outcome-report_4699, secondary-report_2264
- Reasoning: metrics 2/2 entries match the recomputation; ad_51@scope_1279: creative condition met per inspection; creative inspections (inspect_creative_local): ad_50=no, ad_51=yes; 2 creative rec(s): ad_50 served creative image as served; ad_51 served creative image as served
- Decision: ad_51@scope_1279 $125 / scope cap $125 / sec 4.92% <= 8; unallocated $0 of $125

### case_408 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-08; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1130, outcome-report_2356, secondary-report_1199, delivery_1131, outcome-report_2358, secondary-report_1200
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_114@scope_536 $145 / sec 8.00% <= 10; unallocated $0 of $145

### case_409 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-29; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2239, outcome-report_5261, secondary-report_2267, delivery_2238, outcome-report_5260, secondary-report_2266
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_409; 1 proposed; ad_212@scope_1281: creative condition met per inspection; creative inspections (inspect_creative_local): ad_212=yes, ad_213=no; 2 creative rec(s): ad_212 tilted dresser and open drawers in actual image image 1: tilted white dresser with four open drawers; ad_213 actual image shows tilted dresser and open drawers image 1: upright white dresser with closed drawers, no tilt
- Decision: ad_212@scope_1281 $120 / scope cap $120 / limit ad-limit_898 $120 / sec 9.80% <= 12; unallocated $0 of $120

### case_411 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_638, outcome-report_1332, secondary-report_732, delivery_637, outcome-report_1330, secondary-report_731
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_411; 0 proposed
- Decision: ad_171@scope_202 $120 / scope cap $120 / sec 9.09% <= 10; unallocated $0 of $120

### case_412 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-05; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_535, outcome-report_1126, secondary-report_625, delivery_536, delivery_537, outcome-report_1128
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_412; 0 proposed
- Decision: ad_146@scope_135 $130 / scope cap $130 / sec 8.89% <= 10; unallocated $0 of $130

### case_413 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-05-09; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2241, outcome-report_4709, secondary-report_2269, delivery_2242, outcome-report_4711, secondary-report_2270
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_127@scope_1284 $160 / scope cap $160 / sec 8.11% <= 10; unallocated $0 of $160

### case_414 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-23; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_801, outcome-report_1601, secondary-report_870, delivery_803, outcome-report_1605, secondary-report_872
- Reasoning: metrics 3/3 entries match the recomputation; priced test $60 vs available $41, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_92@scope_321 $73 / scope cap $91 / limit ad-limit_61 $73 / sec 7.55% <= 10; ad_93@scope_322 $70 / scope cap $70 / sec 8.16% <= 10; unallocated $41 of $184

### case_415 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_612, outcome-report_1280, secondary-report_704, delivery_611, outcome-report_1278, secondary-report_703
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_415; 0 proposed
- Decision: ad_166@scope_185 $145 / scope cap $145 / sec 6.60% <= 8; unallocated $0 of $145

### case_416 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-21; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2436, outcome-report_5108, secondary-report_2447, delivery_2437, outcome-report_5110, secondary-report_2448
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_107@scope_1429 $80 / limit ad-limit_582 $80 / sec 0.00% <= 2; ad_108@scope_1430 $45 / limit ad-limit_583 $60 / sec 0.00% <= 2; unallocated $15 of $140

### case_417 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-22; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1136, outcome-report_2368, secondary-report_1205, delivery_1137, outcome-report_2370, secondary-report_1206
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_24@scope_540 $140 / sec 8.00% <= 8; unallocated $0 of $140

### case_418 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-19; 12 refs (scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1139, outcome-report_2377, secondary-report_1208, delivery_1140, outcome-report_2375, secondary-report_1209
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_542 $150 / scope cap $150 / sec 7.56% <= 10; unallocated $0 of $150

### case_419 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-28; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1702, outcome-report_3577, secondary-report_1771, delivery_1703, outcome-report_3579, secondary-report_1772
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_01@scope_906 $60 / scope cap $60 / limit ad-limit_332 $60 / sec 9.46% <= 12; ad_05@scope_907 $35 / scope cap $35 / sec 9.73% <= 12; unallocated $25 of $120

### case_421 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-02-18; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1144, outcome-report_2388, secondary-report_1213, delivery_1145, outcome-report_2386, secondary-report_1214
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_24@scope_546 $140 / scope cap $140 / sec 5.83% <= 8; unallocated $0 of $140

### case_422 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-01-27; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1146, outcome-report_2393, secondary-report_1215, delivery_1147, outcome-report_2391, secondary-report_1216
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_547 $120 / sec 9.52% <= 12; unallocated $0 of $120

### case_423 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-09-16; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1705, outcome-report_3584, secondary-report_1774, delivery_1706, outcome-report_3586, secondary-report_1775
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_64@scope_909 $70 / scope cap $140 / limit ad-limit_337 $70 / sec 1.92% <= 5; unallocated $70 of $140

### case_424 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_582, outcome-report_1220, secondary-report_673, delivery_581, outcome-report_1218, secondary-report_672
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_424; 0 proposed
- Decision: ad_157@scope_165 $120 / scope cap $120 / sec 7.07% <= 8; unallocated $0 of $120

### case_425 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-10-18; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2245, outcome-report_4718, secondary-report_2272, delivery_2246, outcome-report_4720, secondary-report_2273
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_97@scope_1287 $130 / scope cap $130 / sec 8.51% <= 10; unallocated $0 of $130

### case_426 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-09; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_765, outcome-report_1529, secondary-report_834, delivery_767, outcome-report_1533, secondary-report_836
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_21@scope_297 $58 / scope cap $76 / limit ad-limit_25 $58 / sec 5.88% <= 8; ad_23@scope_298 $77 / scope cap $77 / sec 6.25% <= 8; unallocated $46 of $181

### case_427 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-09; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_701, outcome-report_1458, secondary-report_799, delivery_702, outcome-report_1460, secondary-report_800
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_427; 0 proposed
- Decision: ad_185@scope_244 $125 / scope cap $125 / sec 10.87% <= 12; unallocated $0 of $125

### case_429 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-23; 12 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_1148, outcome-report_2395, secondary-report_2524, delivery_1149, outcome-report_2397, secondary-report_2525
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: no allocation; unallocated $140 of $140

### case_430 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1713, outcome-report_3600, secondary-report_1782, delivery_1714, outcome-report_3602, secondary-report_1783
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_67@scope_913 $72 / scope cap $72 / limit ad-limit_338 $72 / sec 4.65% <= 8; ad_68@scope_914 $35 / scope cap $35 / sec 5.88% <= 8; unallocated $38 of $145

### case_431 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1151, outcome-report_2405, secondary-report_2503, delivery_1152, outcome-report_2404, secondary-report_2504
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_24@scope_550 $140 / scope cap $140 / sec 85.71% >= 84; unallocated $0 of $140

### case_432 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-09; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1154, outcome-report_2411, secondary-report_1223, delivery_1155, outcome-report_2410, secondary-report_1224
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_23@scope_552 $67 / limit ad-limit_112 $67 / sec 6.06% <= 8; unallocated $68 of $135

### case_433 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 4 scopes (1 eligible); 4 ad×scope retrieved at 2026-02-22; 16 refs (scope 4, delivery 3, outcome 3, limit 2, case 1, brief 1, secondary 1, ad 1); e.g. delivery_715, outcome-report_1486, secondary-report_813, delivery_716, outcome-report_1488, delivery_718
- Reasoning: metrics 1/1 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_24@scope_253 $110 / scope cap $110 / limit ad-limit_698 $110 / sec 5.56% <= 8; unallocated $30 of $140

### case_434 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-09-18; 17 refs (scope 4, delivery 4, outcome 4, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1717, outcome-report_3609, secondary-report_1786, delivery_1719, outcome-report_3613, secondary-report_1788
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_64@scope_918 $140 / scope cap $140 / sec 2.63% <= 5; unallocated $0 of $140

### case_435 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-03; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2250, outcome-report_5277, secondary-report_2276, delivery_2249, outcome-report_5276, secondary-report_2275
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_435; 1 proposed; ad_220@scope_1289: creative condition met per inspection; creative inspections (inspect_creative_local): ad_220=yes, ad_221=no; 3 creative rec(s): ad_220 video opening 00:08.9–00:10.5; ad_220 placement condition 00:04.9–00:10.5
- Decision: ad_220@scope_1289 $160 / scope cap $160 / limit ad-limit_946 $160 / sec 7.41% <= 10; unallocated $0 of $160

### case_436 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1720, outcome-report_3615, secondary-report_1789, delivery_1721, outcome-report_3617, secondary-report_1790
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_68@scope_920 $72 / limit ad-limit_343 $72 / sec 6.35% <= 8; unallocated $73 of $145

### case_437 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-08; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_690, outcome-report_1436, secondary-report_787, delivery_691, outcome-report_1438, secondary-report_788
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_437; 0 proposed
- Decision: ad_127@scope_237 $160 / scope cap $160 / sec 8.79% <= 10; unallocated $0 of $160

### case_438 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-10; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_603, outcome-report_1262, secondary-report_695, delivery_602, outcome-report_1260, secondary-report_694
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_438; 0 proposed
- Decision: ad_163@scope_179 $135 / scope cap $135 / sec 10.81% <= 12; unallocated $0 of $135

### case_440 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-13; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1160, outcome-report_2424, secondary-report_1229, delivery_1161, outcome-report_2426, secondary-report_1230
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_29@scope_556 $138 / limit ad-limit_712 $138 / sec 7.46% <= 10; unallocated $7 of $145

### case_441 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-08-20; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1722, outcome-report_3619, secondary-report_1791, delivery_1723, outcome-report_3621, secondary-report_1792
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_47@scope_921 $60 / scope cap $60 / limit ad-limit_345 $60 / sec 5.84% <= 8; ad_47@scope_922 $35 / scope cap $35 / sec 4.84% <= 8; unallocated $25 of $120

### case_442 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-06-02; 18 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, segment 2, case 1, brief 1, limit 1); e.g. delivery_761, outcome-report_1521, secondary-report_830, delivery_759, outcome-report_1517, secondary-report_828
- Reasoning: metrics 3/3 entries match the recomputation; 1 creative rec(s): ad_13 video opening 00:03–00:04
- Decision: ad_13@scope_293 $62 / scope cap $80 / limit ad-limit_19 $62 / sec 8.00% <= 10; ad_12@scope_294 $58 / scope cap $64 / sec 8.33% <= 10; unallocated $0 of $120

### case_443 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-09-16; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1725, outcome-report_3626, secondary-report_1794, delivery_1726, outcome-report_3628, secondary-report_1795
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_63@scope_923 $140 / scope cap $140 / limit ad-limit_347 $140 / sec 2.54% <= 5; unallocated $0 of $140

### case_444 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-11-18; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1728, outcome-report_3632, secondary-report_1797, delivery_1727, outcome-report_3630, secondary-report_1796
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_85@scope_925 $60 / scope cap $60 / limit ad-limit_351 $60 / sec 7.65% <= 10; ad_86@scope_926 $35 / scope cap $35 / sec 7.41% <= 10; unallocated $25 of $120

### case_446 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-22; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_806, outcome-report_1611, secondary-report_875, delivery_804, outcome-report_1607, secondary-report_873
- Reasoning: metrics 3/3 entries match the recomputation; priced test $54 vs available $54, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_102@scope_323 $51 / scope cap $86 / limit ad-limit_64 $51 / sec 4.17% <= 8; ad_101@scope_324 $71 / scope cap $71 / sec 6.67% <= 8; unallocated $54 of $176

### case_447 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-01-30; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1735, outcome-report_3648, secondary-report_1804, delivery_1736, outcome-report_3650, secondary-report_1805
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_05@scope_930 $120 / scope cap $120 / sec 10.47% <= 12; unallocated $0 of $120

### case_448 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-10-18; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2252, outcome-report_4733, secondary-report_2278, delivery_2253, outcome-report_4735, secondary-report_2279
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_97@scope_1292 $130 / scope cap $130 / sec 8.51% <= 10; unallocated $0 of $130

### case_449 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-26; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_644, delivery_645, outcome-report_1344, outcome-report_1346, secondary-report_738, secondary-report_739
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_449; 0 proposed
- Decision: ad_173@scope_206 $125 / scope cap $125 / sec 9.17% <= 10; unallocated $0 of $125

### case_450 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-05-08; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1739, outcome-report_3656, secondary-report_1808, delivery_1740, outcome-report_3658, secondary-report_1809
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_128@scope_933 $160 / scope cap $160 / sec 8.33% <= 10; unallocated $0 of $160

### case_451 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2256, outcome-report_4741, secondary-report_2281, delivery_2257, outcome-report_4743, secondary-report_2282
- Reasoning: metrics 2/2 entries match the recomputation; ad_50@scope_1294: creative condition met per inspection; creative inspections (inspect_creative_local): ad_50=yes, ad_51=no; 2 creative rec(s): ad_50 served creative image as served; ad_51 served creative image as served
- Decision: ad_50@scope_1294 $125 / scope cap $125 / sec 5.77% <= 8; unallocated $0 of $125

### case_452 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-21; 18 refs (ad 5, scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1); e.g. delivery_2259, outcome-report_4747, secondary-report_2284, delivery_2260, outcome-report_4749, secondary-report_2285
- Reasoning: metrics 2/2 entries match the recomputation; ad_72@scope_1297: creative condition met per inspection; creative inspections (inspect_creative_local): ad_71=no, ad_72=yes; 2 creative rec(s): ad_71 served creative image as served; ad_72 served creative image as served
- Decision: ad_72@scope_1297 $150 / scope cap $150 / sec 8.00% <= 10; unallocated $0 of $150

### case_453 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1163, outcome-report_2431, secondary-report_1232, delivery_1164, outcome-report_2433, secondary-report_1233
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_98@scope_558 $130 / sec 8.00% <= 10; unallocated $0 of $130

### case_454 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-06; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2262, outcome-report_5264, secondary-report_2287, delivery_2263, outcome-report_5265, secondary-report_2288
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_454; 1 proposed; ad_215@scope_1299: creative condition met per inspection; creative inspections (inspect_creative_local): ad_214=no, ad_215=yes; 2 creative rec(s): ad_214 visible finish - light silver device hero image 1: black-finish device hero (rear and front views); ad_215 visible finish - light silver device hero image 1: light silver/white rear device hero visible
- Decision: ad_215@scope_1299 $155 / scope cap $155 / limit ad-limit_910 $155 / sec 5.97% <= 8; unallocated $0 of $155

### case_455 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-19; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2265, outcome-report_5268, secondary-report_2290, delivery_2266, outcome-report_5269, secondary-report_2291
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_455; 1 proposed; ad_217@scope_1301: creative condition met per inspection; creative inspections (inspect_creative_local): ad_216=no, ad_217=yes; 2 creative rec(s): ad_216 placement condition image as served; ad_217 placement condition image as served
- Decision: ad_217@scope_1301 $120 / scope cap $120 / limit ad-limit_922 $120 / sec 7.81% <= 10; unallocated $0 of $120

### case_456 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/samsung.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-26; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2269, outcome-report_5225, secondary-report_2294, delivery_2268, outcome-report_5224, secondary-report_2293
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_456; 1 proposed; ad_194@scope_1303: creative condition met per inspection; creative inspections (inspect_creative_local): ad_194=yes, ad_195=no; 3 creative rec(s): ad_194 video opening 00:10.8–00:12; ad_194 placement condition 00:07.8–00:12
- Decision: ad_194@scope_1303 $160 / scope cap $160 / limit ad-limit_790 $160 / sec 7.46% <= 10; unallocated $0 of $160

### case_457 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-22; 23 refs (delivery 4, outcome 4, limit 4, secondary 3, ad 3, scope 2, case 1, brief 1, ab 1); e.g. delivery_618, delivery_619, outcome-report_1292, outcome-report_1294, secondary-report_711, secondary-report_712
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_457; 0 proposed; ad_167@scope_189: creative condition met per inspection; creative inspections (inspect_creative_local): ad_167=yes, ad_71=yes; 2 creative rec(s): ad_167 top 76% storefront crop with no other-store address image 1: storefront in top 76% with no address visible; ad_71 cleared render crop and address exclusion image 1: storefront artwork with no store address visible; "In Panchvati, Nashik? Visit the Amul Scooping Parlour and pick a flavour at the counter."
- Decision: ad_167@scope_189 $150 / scope cap $150 / limit ad-limit_706 $150 / sec 8.41% <= 10; unallocated $0 of $150

### case_458 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_588, outcome-report_1232, secondary-report_679, delivery_587, outcome-report_1230, secondary-report_678
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_458; 0 proposed
- Decision: ad_159@scope_169 $125 / scope cap $125 / sec 7.08% <= 8; unallocated $0 of $125

### case_459 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-02-22; 16 refs (scope 3, delivery 3, outcome 3, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_2271, outcome-report_4771, secondary-report_2296, delivery_2272, outcome-report_4773, secondary-report_2297
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_24@scope_1306 $110 / scope cap $110 / limit ad-limit_701 $110 / sec 4.65% <= 8; unallocated $30 of $140

### case_460 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-06-20; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1745, outcome-report_3668, secondary-report_1814, delivery_1746, outcome-report_3670, secondary-report_1815
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_123@scope_935 $155 / scope cap $155 / sec 5.77% <= 8; unallocated $0 of $155

### case_461 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-18; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1166, outcome-report_2437, secondary-report_1235, delivery_1167, outcome-report_2439, secondary-report_1236
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_97@scope_560 $130 / sec 10.00% <= 10; unallocated $0 of $130

### case_462 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1751, outcome-report_3680, secondary-report_1820, delivery_1752, outcome-report_3682, secondary-report_1821
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_939 $62 / limit ad-limit_357 $62 / sec 2.53% <= 6; unallocated $63 of $125

### case_463 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-24; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1753, outcome-report_3684, secondary-report_1822, delivery_1754, outcome-report_3686, secondary-report_1823
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_92@scope_940 $62 / scope cap $62 / limit ad-limit_358 $62 / sec 6.67% <= 10; ad_93@scope_941 $35 / scope cap $35 / sec 4.76% <= 10; unallocated $28 of $125

### case_464 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-12-19; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1758, outcome-report_3695, secondary-report_1827, delivery_1759, outcome-report_3697, secondary-report_1828
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_943 $125 / scope cap $125 / sec 3.33% <= 6; unallocated $0 of $125

### case_465 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-11-04; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2440, outcome-report_5116, secondary-report_2451, delivery_2438, outcome-report_5112, secondary-report_2449
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_37@scope_1431 $57 / scope cap $155 / limit ad-limit_586 $57 / sec 6.25% <= 8; ad_38@scope_1432 $88 / limit ad-limit_587 $88 / sec 5.59% <= 8; unallocated $10 of $155

### case_466 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1169, outcome-report_2443, secondary-report_1238, delivery_1170, outcome-report_2445, secondary-report_1239
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_562 $125 / sec 4.00% <= 6; unallocated $0 of $125

### case_467 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-06-03; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1762, outcome-report_3703, secondary-report_1831, delivery_1763, outcome-report_3705, secondary-report_1832
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_13@scope_945 $130 / scope cap $130 / limit ad-limit_361 $130 / sec 7.41% <= 10; unallocated $0 of $130

### case_468 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-06-18; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1764, outcome-report_3707, secondary-report_1833, delivery_1765, outcome-report_3709, secondary-report_1834
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_123@scope_947 $155 / scope cap $155 / limit ad-limit_365 $155 / sec 4.76% <= 8; unallocated $0 of $155

### case_469 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-11-08; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2275, outcome-report_4779, secondary-report_2299, delivery_2276, outcome-report_4781, secondary-report_2300
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_1309 $155 / scope cap $155 / sec 5.41% <= 8; unallocated $0 of $155

### case_470 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-24; 16 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_1173, outcome-report_2451, secondary-report_1242, delivery_1172, outcome-report_2452, secondary-report_1241
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: no allocation; unallocated $135 of $135

### case_471 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-16; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_562, outcome-report_1180, secondary-report_652, delivery_561, outcome-report_1178, secondary-report_651
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_471; 0 proposed
- Decision: ad_153@scope_152 $150 / scope cap $150 / sec 9.20% <= 10; unallocated $0 of $150

### case_472 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1766, outcome-report_3711, secondary-report_1835, delivery_1767, outcome-report_3713, secondary-report_1836
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_51@scope_949 $62 / scope cap $62 / limit ad-limit_369 $62 / sec 5.45% <= 8; ad_51@scope_950 $35 / scope cap $35 / sec 5.43% <= 8; unallocated $28 of $125

### case_473 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-05; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1769, outcome-report_3718, secondary-report_1838, delivery_1770, outcome-report_3720, secondary-report_1839
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_38@scope_952 $77 / limit ad-limit_373 $77 / sec 5.26% <= 8; unallocated $78 of $155

### case_474 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_681, outcome-report_1418, secondary-report_777, delivery_682, outcome-report_1420, secondary-report_778
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_474; 0 proposed
- Decision: ad_182@scope_231 $155 / scope cap $155 / sec 7.53% <= 8; unallocated $0 of $155

### case_477 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-04; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1179, outcome-report_2464, secondary-report_1248, delivery_1178, outcome-report_2462, secondary-report_1247
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_12@scope_568 $116 / limit ad-limit_719 $116 / sec 7.14% <= 10; unallocated $14 of $130

### case_479 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-17; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_675, outcome-report_1406, secondary-report_770, delivery_676, outcome-report_1408, secondary-report_771
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_479; 0 proposed
- Decision: ad_181@scope_227 $150 / scope cap $150 / sec 8.74% <= 10; unallocated $0 of $150

### case_480 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-04-08; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1773, outcome-report_3726, secondary-report_1842, delivery_1774, outcome-report_3728, secondary-report_1843
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_58@scope_955 $135 / scope cap $135 / limit ad-limit_379 $135 / sec 8.75% <= 12; unallocated $0 of $135

### case_481 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-25; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1184, outcome-report_2475, secondary-report_1253, delivery_1185, outcome-report_2477, secondary-report_1254
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_107@scope_572 $140 / sec 2.00% <= 2; unallocated $0 of $140

### case_482 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-22; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1188, outcome-report_2482, secondary-report_1257, delivery_1187, outcome-report_2484, secondary-report_1256
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_101@scope_574 $67 / scope cap $135 / limit ad-limit_113 $67 / sec 5.94% <= 8; unallocated $68 of $135

### case_483 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-12-20; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2279, outcome-report_4787, secondary-report_2302, delivery_2280, outcome-report_4789, secondary-report_2303
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_1312 $145 / scope cap $145 / sec 4.44% <= 8; unallocated $0 of $145

### case_484 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-09-18; 17 refs (scope 4, delivery 4, outcome 4, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1775, outcome-report_3730, secondary-report_1844, delivery_1777, outcome-report_3734, secondary-report_1846
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_63@scope_957 $140 / scope cap $140 / sec 2.67% <= 5; unallocated $0 of $140

### case_485 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nvidia.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-08-23; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2283, outcome-report_4795, secondary-report_2305, delivery_2284, outcome-report_4797, secondary-report_2306
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_46@scope_1315 $120 / scope cap $120 / sec 4.08% <= 8; unallocated $0 of $120

### case_486 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-18; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_609, outcome-report_1274, secondary-report_701, delivery_608, outcome-report_1272, secondary-report_700
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_486; 0 proposed
- Decision: ad_165@scope_183 $140 / scope cap $140 / sec 4.35% <= 5; unallocated $0 of $140

### case_487 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-01-27; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1190, outcome-report_2491, secondary-report_1259, delivery_1191, outcome-report_2490, secondary-report_1260
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_05@scope_576 $60 / limit ad-limit_114 $60 / sec 9.88% <= 12; unallocated $60 of $120

### case_488 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-04-23; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1779, outcome-report_3738, secondary-report_1848, delivery_1780, outcome-report_3740, secondary-report_1849
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_75@scope_961 $155 / scope cap $155 / limit ad-limit_383 $155 / sec 15.62% <= 18; unallocated $0 of $155

### case_490 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-04-22; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_795, outcome-report_1589, secondary-report_864, delivery_797, outcome-report_1593, secondary-report_866
- Reasoning: metrics 3/3 entries match the recomputation; priced test $56 vs available $41, fits=False; comparisons: none analyzed; 1 proposed
- Decision: ad_75@scope_317 $85 / scope cap $103 / limit ad-limit_55 $85 / sec 16.00% <= 18; ad_76@scope_318 $78 / scope cap $78 / sec 15.22% <= 18; unallocated $41 of $204

### case_491 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-08-28; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1783, outcome-report_3746, secondary-report_1852, delivery_1784, outcome-report_3748, secondary-report_1853
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_132@scope_964 $120 / scope cap $120 / sec 7.14% <= 10; unallocated $0 of $120

### case_492 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-06-18; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1787, outcome-report_3754, secondary-report_1856, delivery_1788, outcome-report_3756, secondary-report_1857
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_124@scope_967 $77 / scope cap $125 / limit ad-limit_389 $77 / sec 4.35% <= 8; unallocated $78 of $155

### case_494 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2287, outcome-report_4803, secondary-report_2308, delivery_2288, outcome-report_4805, secondary-report_2309
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_1318 $125 / scope cap $125 / sec 2.70% <= 6; unallocated $0 of $125

### case_495 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-08-25; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2441, outcome-report_5118, secondary-report_2452, delivery_2442, outcome-report_5120, secondary-report_2453
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_131@scope_1433 $70 / scope cap $105 / limit ad-limit_590 $70 / sec 8.33% <= 10; ad_132@scope_1434 $50 / scope cap $85 / limit ad-limit_591 $50 / sec 6.94% <= 10; unallocated $0 of $120

### case_497 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-08; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1198, outcome-report_2506, secondary-report_1267, delivery_1199, outcome-report_2508, secondary-report_1268
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_113@scope_581 $145 / sec 10.00% <= 10; unallocated $0 of $145

### case_498 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1201, outcome-report_2514, secondary-report_1270, delivery_1202, outcome-report_2513, secondary-report_1271
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_68@scope_583 $72 / scope cap $145 / limit ad-limit_115 $72 / sec 5.41% <= 8; unallocated $73 of $145

### case_499 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-03-25; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1792, outcome-report_3765, secondary-report_1861, delivery_1793, outcome-report_3767, secondary-report_1862
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_41@scope_970 $160 / scope cap $160 / limit ad-limit_393 $160 / sec 7.94% <= 10; unallocated $0 of $160

### case_500 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-11; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2443, outcome-report_5122, secondary-report_2454, delivery_2444, outcome-report_5124, secondary-report_2455
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_139@scope_1435 $75 / scope cap $90 / limit ad-limit_594 $75 / sec 9.15% <= 12; ad_140@scope_1436 $55 / scope cap $75 / limit ad-limit_595 $55 / sec 8.93% <= 12; unallocated $0 of $130

### case_501 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-18; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_606, outcome-report_1268, secondary-report_698, delivery_605, outcome-report_1266, secondary-report_697
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_501; 0 proposed
- Decision: ad_164@scope_181 $140 / scope cap $140 / sec 3.74% <= 5; unallocated $0 of $140

### case_502 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-01-31; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2291, outcome-report_4812, secondary-report_2311, delivery_2292, outcome-report_4814, secondary-report_2312
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_01@scope_1321 $120 / scope cap $120 / sec 9.09% <= 12; unallocated $0 of $120

### case_503 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-09; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_704, outcome-report_1464, secondary-report_802, delivery_705, outcome-report_1466, secondary-report_803
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_503; 0 proposed
- Decision: ad_186@scope_246 $125 / scope cap $125 / sec 11.46% <= 12; unallocated $0 of $125

### case_505 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-15; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1801, outcome-report_3783, secondary-report_1870, delivery_1800, outcome-report_3781, secondary-report_1869
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_117@scope_975 $75 / scope cap $75 / limit ad-limit_397 $75 / sec 7.59% <= 10; ad_118@scope_976 $35 / scope cap $35 / sec 7.28% <= 10; unallocated $40 of $150

### case_507 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-08; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1206, outcome-report_2523, secondary-report_1275, delivery_1207, outcome-report_2525, secondary-report_1276
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_586 $155 / scope cap $155 / sec 8.00% <= 8; unallocated $0 of $155

### case_510 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-29; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1212, outcome-report_2536, secondary-report_1281, delivery_1213, outcome-report_2538, secondary-report_1282
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_132@scope_590 $120 / scope cap $120 / sec 8.00% <= 10; unallocated $0 of $120

### case_512 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1809, outcome-report_3800, secondary-report_1878, delivery_1810, outcome-report_3802, secondary-report_1879
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_11@scope_980 $62 / scope cap $62 / limit ad-limit_399 $62 / sec 3.70% <= 6; ad_11@scope_981 $35 / scope cap $35 / sec 3.45% <= 6; unallocated $28 of $125

### case_513 — WARN
objective.idle_budget: $135 left unallocated while fundable ad_102@scope_1323 still had $135 room (plan excluded it: creative condition (ad-limit_659) not met: Full render shows only one Da Hong Pao oolong cup with brown cap; no green-topped cup and no pair of matcha presentations are visible. Copy mention of matcha does not meet a visual show requirement. [decided by vision model; local checker undecided])
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/chagee.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-24; 19 refs (limit 5, delivery 3, outcome 3, scope 2, secondary 2, ad 2, case 1, brief 1); e.g. delivery_2296, outcome-report_4823, secondary-report_2499, delivery_2295, outcome-report_4821, secondary-report_2314
- Reasoning: metrics 2/2 entries match the recomputation; creative inspections (inspect_creative_local): ad_101=yes, ad_102=no; 2 creative rec(s): ad_101 attached image image 1: green-topped cup (left) and capped cup (right) together; ad_102 pickup card visual must show both matcha presentations together including green-topped cup, oolong single-serve excluded image 1: single tan cup with dark-brown cap labeled 'tea'ramisu Da Hong Pao Milk tea with Cap'
- Decision: no allocation; unallocated $135 of $135 | issues: [WARN] $135 left unallocated while fundable ad_102@scope_1323 still had $135 room (plan excluded it: creative condition (ad-limit_659) not met: Full render shows only one Da Hong Pao oolong cup with brown cap; no green-topped cup and no pair of matcha presentations are visible. Copy mention of matcha does not meet a visual show requirement. [decided by vision model; local checker undecided])

### case_514 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-09-24; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1812, outcome-report_3807, secondary-report_1881, delivery_1813, outcome-report_3809, secondary-report_1882
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_93@scope_983 $62 / scope cap $80 / limit ad-limit_403 $62 / sec 7.64% <= 10; unallocated $63 of $125

### case_515 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-19; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2445, outcome-report_5126, secondary-report_2456, delivery_2446, outcome-report_5128, secondary-report_2457
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_72@scope_1437 $85 / limit ad-limit_598 $85 / sec 8.00% <= 10; ad_71@scope_1438 $65 / scope cap $150 / limit ad-limit_599 $65 / sec 9.09% <= 10; unallocated $0 of $150

### case_516 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2298, outcome-report_4827, secondary-report_2317, delivery_2299, outcome-report_4829, secondary-report_2318
- Reasoning: metrics 2/2 entries match the recomputation; ad_11@scope_1325: creative condition met per inspection; creative inspections (inspect_creative_local): ad_09=no, ad_11=yes; 2 creative rec(s): ad_09 served creative image as served; ad_11 served creative image as served
- Decision: ad_11@scope_1325 $125 / scope cap $125 / sec 2.94% <= 6; unallocated $0 of $125

### case_517 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-05-17; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2301, outcome-report_4833, secondary-report_2320, delivery_2302, outcome-report_4835, secondary-report_2321
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_33@scope_1328 $150 / scope cap $150 / sec 6.06% <= 10; unallocated $0 of $150

### case_518 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/hersheys.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-07; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1218, outcome-report_2551, secondary-report_1287, delivery_1219, outcome-report_2550, secondary-report_1288
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_127@scope_594 $160 / scope cap $160 / limit ad-limit_764 $160 / sec 7.69% <= 10; unallocated $0 of $160

### case_519 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/postman.md; 4 scopes (3 eligible); 4 ad×scope retrieved at 2026-02-21; 18 refs (scope 4, delivery 4, outcome 4, secondary 3, case 1, brief 1, ad 1); e.g. delivery_1814, outcome-report_3811, secondary-report_1883, delivery_1815, outcome-report_3813, secondary-report_1884
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_24@scope_984 $140 / scope cap $140 / sec 6.35% <= 8; unallocated $0 of $140

### case_520 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-04; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1222, outcome-report_2557, secondary-report_1291, delivery_1221, outcome-report_2558, secondary-report_1290
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_13@scope_596 $123 / limit ad-limit_724 $123 / sec 7.89% <= 10; unallocated $7 of $130

### case_521 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-26; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1224, outcome-report_2562, secondary-report_1293, delivery_1225, outcome-report_2564, secondary-report_1294
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_75@scope_598 $155 / scope cap $155 / sec 18.00% <= 18; unallocated $0 of $155

### case_522 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-09-23; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1227, outcome-report_2570, secondary-report_1296, delivery_1228, outcome-report_2569, secondary-report_1297
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_93@scope_600 $62 / limit ad-limit_116 $62 / sec 7.69% <= 10; unallocated $63 of $125

### case_523 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-17; 14 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2447, outcome-report_5130, secondary-report_2458, delivery_2448, outcome-report_5132, secondary-report_2459
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_85@scope_1439 $70 / scope cap $120 / limit ad-limit_602 $70 / sec 7.97% <= 10; ad_86@scope_1440 $35 / scope cap $120 / limit ad-limit_603 $50 / sec 7.79% <= 10; unallocated $15 of $120

### case_525 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-21; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1229, outcome-report_2575, secondary-report_1298, delivery_1230, outcome-report_2574, secondary-report_1299
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_108@scope_601 $70 / scope cap $140 / limit ad-limit_117 $70 / sec 0.00% <= 2; unallocated $70 of $140

### case_526 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-15; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1822, outcome-report_3828, secondary-report_1891, delivery_1821, outcome-report_3826, secondary-report_1890
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_97@scope_990 $65 / scope cap $65 / limit ad-limit_407 $65 / sec 5.88% <= 10; ad_98@scope_991 $35 / scope cap $35 / sec 6.25% <= 10; unallocated $30 of $130

### case_528 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-17; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_652, outcome-report_1360, secondary-report_746, delivery_651, outcome-report_1358, secondary-report_745
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_528; 0 proposed
- Decision: ad_174@scope_211 $130 / scope cap $130 / sec 8.85% <= 10; unallocated $0 of $130

### case_529 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-24; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1826, outcome-report_3837, secondary-report_1895, delivery_1827, outcome-report_3839, secondary-report_1896
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_93@scope_994 $62 / scope cap $62 / limit ad-limit_413 $62 / sec 7.50% <= 10; ad_93@scope_995 $35 / scope cap $35 / sec 4.76% <= 10; unallocated $28 of $125

### case_531 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-24; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_663, outcome-report_1382, secondary-report_758, delivery_664, outcome-report_1384, secondary-report_759
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_531; 0 proposed
- Decision: ad_177@scope_219 $140 / scope cap $140 / sec 1.18% <= 2; unallocated $0 of $140

### case_532 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2449, outcome-report_5134, secondary-report_2460, delivery_2450, outcome-report_5136, secondary-report_2461
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_1441 $125 / scope cap $125 / sec 3.85% <= 6; unallocated $0 of $125

### case_533 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-24; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2451, outcome-report_5138, secondary-report_2462, delivery_2453, outcome-report_5142, secondary-report_2464
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_41@scope_1442 $60 / limit ad-limit_606 $60 / sec 5.56% <= 10; ad_42@scope_1443 $90 / scope cap $135 / limit ad-limit_607 $90 / sec 6.67% <= 10; unallocated $10 of $160

### case_534 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-08-29; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2305, outcome-report_4842, secondary-report_2323, delivery_2306, outcome-report_4844, secondary-report_2324
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_1331 $120 / scope cap $120 / sec 8.33% <= 10; unallocated $0 of $120

### case_535 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-09-15; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1235, outcome-report_2591, secondary-report_1304, delivery_1236, outcome-report_2589, secondary-report_1305
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_63@scope_605 $140 / scope cap $140 / sec 2.31% <= 5; unallocated $0 of $140

### case_536 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-23; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2310, outcome-report_5245, secondary-report_2327, delivery_2309, outcome-report_5244, secondary-report_2326
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_536; 1 proposed; ad_205@scope_1333: creative condition met per inspection; creative inspections (inspect_creative_local): ad_204=no, ad_205=yes; 3 creative rec(s): ad_205 video opening 00:24.4–00:25.8; ad_204 placement condition 00:20.7–00:24.5
- Decision: ad_205@scope_1333 $140 / scope cap $140 / limit ad-limit_849 $140 / sec 0.00% <= 2; unallocated $0 of $140

### case_537 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-01-14; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1829, outcome-report_3844, secondary-report_1898, delivery_1830, outcome-report_3846, secondary-report_1899
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_55@scope_996 $65 / scope cap $65 / limit ad-limit_415 $65 / sec 15.56% <= 20; ad_55@scope_997 $35 / scope cap $35 / sec 17.71% <= 20; unallocated $30 of $130

### case_538 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-12-12; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1832, outcome-report_3851, secondary-report_1901, delivery_1833, outcome-report_3853, secondary-report_1902
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_23@scope_999 $135 / scope cap $135 / sec 3.51% <= 8; unallocated $0 of $135

### case_539 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ikea.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-30; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_523, outcome-report_1102, secondary-report_612, delivery_524, outcome-report_1104, secondary-report_613
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_539; 0 proposed
- Decision: ad_143@scope_127 $120 / scope cap $120 / sec 11.02% <= 12; unallocated $0 of $120

### case_541 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-11-14; 17 refs (delivery 4, outcome 4, scope 3, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_711, outcome-report_1478, secondary-report_809, delivery_712, outcome-report_1480, secondary-report_810
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_541; 1 proposed
- Decision: ad_139@scope_250 $130 / scope cap $130 / sec 10.87% <= 12; unallocated $0 of $130

### case_542 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-25; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1237, outcome-report_2593, secondary-report_1306, delivery_1238, outcome-report_2595, secondary-report_1307
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_108@scope_606 $140 / sec 0.00% <= 2; unallocated $0 of $140

### case_543 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-20; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1841, outcome-report_3870, secondary-report_1910, delivery_1842, outcome-report_3872, secondary-report_1911
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_85@scope_1003 $120 / scope cap $120 / sec 7.38% <= 10; unallocated $0 of $120

### case_544 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-07-15; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1847, outcome-report_3882, secondary-report_1916, delivery_1848, outcome-report_3884, secondary-report_1917
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_117@scope_1006 $150 / limit ad-limit_419 $150 / sec 7.41% <= 10; unallocated $0 of $150

### case_545 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-10-14; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1240, outcome-report_2601, secondary-report_1309, delivery_1241, outcome-report_2600, secondary-report_1310
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_98@scope_608 $65 / scope cap $130 / limit ad-limit_119 $65 / sec 7.95% <= 10; unallocated $65 of $130

### case_546 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-12; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1849, outcome-report_3886, secondary-report_1918, delivery_1850, outcome-report_3888, secondary-report_1919
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_29@scope_1008 $72 / scope cap $72 / limit ad-limit_423 $72 / sec 8.51% <= 10; ad_29@scope_1009 $35 / scope cap $35 / sec 5.88% <= 10; unallocated $38 of $145

### case_547 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-06-20; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1852, outcome-report_3893, secondary-report_1921, delivery_1853, outcome-report_3895, secondary-report_1922
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_124@scope_1011 $155 / scope cap $155 / sec 5.00% <= 8; unallocated $0 of $155

### case_548 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-06; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1242, outcome-report_2604, secondary-report_1311, delivery_1243, outcome-report_2606, secondary-report_1312
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_113@scope_609 $145 / sec 7.29% <= 10; unallocated $0 of $145

### case_550 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_529, outcome-report_1114, secondary-report_618, delivery_530, outcome-report_1116, secondary-report_619
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_550; 0 proposed
- Decision: ad_145@scope_131 $125 / scope cap $125 / sec 5.36% <= 6; unallocated $0 of $125

### case_551 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-10; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1248, outcome-report_2618, secondary-report_1317, delivery_1249, outcome-report_2620, secondary-report_1318
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_136@scope_613 $125 / scope cap $125 / sec 10.00% <= 12; unallocated $0 of $125

### case_552 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-16; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1858, outcome-report_3905, secondary-report_1927, delivery_1859, outcome-report_3907, secondary-report_1928
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_63@scope_1013 $70 / scope cap $70 / limit ad-limit_424 $70 / sec 2.56% <= 5; ad_64@scope_1014 $35 / scope cap $35 / sec 1.89% <= 5; unallocated $35 of $140

### case_553 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-15; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1251, outcome-report_2624, secondary-report_1320, delivery_1252, outcome-report_2626, secondary-report_1321
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_615 $130 / scope cap $130 / sec 12.00% <= 12; unallocated $0 of $130

### case_554 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-06; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1254, outcome-report_2633, secondary-report_1323, delivery_1255, outcome-report_2632, secondary-report_1324
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_114@scope_617 $145 / sec 7.00% <= 10; unallocated $0 of $145

### case_555 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-09-15; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1257, outcome-report_2639, secondary-report_1326, delivery_1258, outcome-report_2638, secondary-report_1327
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_64@scope_619 $70 / scope cap $140 / limit ad-limit_120 $70 / sec 2.00% <= 5; unallocated $70 of $140

### case_556 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-12; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_1861, outcome-report_3912, secondary-report_1930, delivery_1862, outcome-report_3914, secondary-report_1931
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_28@scope_1015 $72 / scope cap $72 / limit ad-limit_426 $72 / sec 8.06% <= 10; ad_29@scope_1016 $35 / scope cap $35 / sec 5.88% <= 10; unallocated $38 of $145

### case_557 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1864, outcome-report_3919, secondary-report_1933, delivery_1865, outcome-report_3921, secondary-report_1934
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_51@scope_1018 $62 / scope cap $125 / limit ad-limit_431 $62 / sec 5.56% <= 8; unallocated $63 of $125

### case_559 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1262, outcome-report_2651, secondary-report_1331, delivery_1263, outcome-report_2650, secondary-report_1332
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_51@scope_622 $62 / scope cap $125 / limit ad-limit_121 $62 / sec 5.68% <= 8; unallocated $63 of $125

### case_561 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-19; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_615, outcome-report_1286, secondary-report_707, delivery_614, outcome-report_1284, secondary-report_706
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_561; 0 proposed
- Decision: ad_67@scope_187 $145 / scope cap $145 / sec 7.29% <= 8; unallocated $0 of $145

### case_562 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/ramp.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-01-17; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1264, outcome-report_2654, secondary-report_1333, delivery_1265, outcome-report_2656, secondary-report_1334
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_54@scope_623 $130 / scope cap $130 / sec 20.00% <= 20; unallocated $0 of $130

### case_565 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-28; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_693, outcome-report_1442, secondary-report_791, delivery_694, delivery_695, outcome-report_1444
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_565; 0 proposed
- Decision: ad_184@scope_239 $120 / scope cap $120 / sec 8.77% <= 10; unallocated $0 of $120

### case_567 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-11-05; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1873, outcome-report_3938, secondary-report_1942, delivery_1874, outcome-report_3940, secondary-report_1943
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_1025 $155 / limit ad-limit_443 $155 / sec 4.60% <= 8; unallocated $0 of $155

### case_568 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1270, outcome-report_2669, secondary-report_1339, delivery_1271, outcome-report_2667, secondary-report_1340
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_09@scope_627 $125 / scope cap $125 / sec 2.96% <= 6; unallocated $0 of $125

### case_569 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 10 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, ad 1); e.g. delivery_2454, outcome-report_5144, secondary-report_2465, delivery_2455, outcome-report_5146, secondary-report_2466
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_51@scope_1444 $125 / scope cap $125 / sec 4.84% <= 8; unallocated $0 of $125

### case_570 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-04; 24 refs (limit 5, segment 4, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2313, outcome-report_4859, secondary-report_2330, delivery_2312, outcome-report_4857, secondary-report_2329
- Reasoning: metrics 2/2 entries match the recomputation; ad_12@scope_1335: creative condition met per inspection; creative inspections (inspect_creative_local): ad_12=yes, ad_13=no; 3 creative rec(s): ad_13 video opening 00:04–00:07.8; ad_12 placement condition text-only unit: copy and CTA
- Decision: ad_12@scope_1335 $130 / scope cap $130 / limit ad-limit_632 $130 / sec 6.52% <= 10; unallocated $0 of $130

### case_571 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-09; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1272, outcome-report_2674, secondary-report_1341, delivery_1273, outcome-report_2672, secondary-report_1342
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_23@scope_628 $67 / limit ad-limit_123 $67 / sec 6.06% <= 8; unallocated $68 of $135

### case_572 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-27; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2315, outcome-report_4863, secondary-report_2332, delivery_2316, outcome-report_4865, secondary-report_2333
- Reasoning: metrics 2/2 entries match the recomputation; ad_131@scope_1337: creative condition met per inspection; creative inspections (inspect_creative_local): ad_131=yes, ad_132=no; 2 creative rec(s): ad_131 served creative image as served; ad_132 served creative image as served
- Decision: ad_131@scope_1337 $120 / scope cap $120 / sec 7.84% <= 10; unallocated $0 of $120

### case_573 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-02-08; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2318, outcome-report_4869, secondary-report_2335, delivery_2319, outcome-report_4871, secondary-report_2336
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_113@scope_1340 $145 / scope cap $145 / sec 7.32% <= 10; unallocated $0 of $145

### case_574 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-05-14; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1875, outcome-report_3942, secondary-report_1944, delivery_1876, outcome-report_3944, secondary-report_1945
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_33@scope_1027 $150 / scope cap $150 / limit ad-limit_447 $150 / sec 5.71% <= 10; unallocated $0 of $150

### case_575 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-14; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1878, outcome-report_3948, secondary-report_1947, delivery_1877, outcome-report_3946, secondary-report_1946
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_34@scope_1029 $75 / scope cap $75 / limit ad-limit_450 $75 / sec 8.51% <= 10; ad_34@scope_1030 $35 / scope cap $35 / sec 7.76% <= 10; unallocated $40 of $150

### case_576 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-04-08; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1880, outcome-report_3953, secondary-report_1949, delivery_1881, outcome-report_3955, secondary-report_1950
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_61@scope_1032 $67 / scope cap $135 / limit ad-limit_455 $67 / sec 9.21% <= 12; unallocated $68 of $135

### case_577 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-20; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1275, outcome-report_2679, secondary-report_1344, delivery_1276, outcome-report_2681, secondary-report_1345
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_51@scope_630 $125 / scope cap $125 / sec 6.00% <= 8; unallocated $0 of $125

### case_578 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-21; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, limit 1, ad 1); e.g. delivery_1278, outcome-report_2688, secondary-report_1347, delivery_1279, outcome-report_2686, secondary-report_1348
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_108@scope_632 $70 / scope cap $140 / limit ad-limit_124 $70 / sec 0.00% <= 2; unallocated $70 of $140

### case_579 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/postman.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-20; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2323, outcome-report_5257, secondary-report_2339, delivery_2322, outcome-report_5256, secondary-report_2338
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_579; 1 proposed; ad_210@scope_1342: creative condition met per inspection; creative inspections (inspect_creative_local): ad_210=yes, ad_211=no; 2 creative rec(s): ad_210 placement condition image as served; ad_211 placement condition image as served
- Decision: ad_210@scope_1342 $140 / scope cap $140 / limit ad-limit_886 $140 / sec 5.88% <= 8; unallocated $0 of $140

### case_580 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-05; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1281, outcome-report_2693, secondary-report_1350, delivery_1282, outcome-report_2695, secondary-report_1351
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_82@scope_634 $160 / scope cap $160 / sec 8.00% <= 10; unallocated $0 of $160

### case_581 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-18; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2325, outcome-report_4883, secondary-report_2341, delivery_2326, outcome-report_4885, secondary-report_2342
- Reasoning: metrics 2/2 entries match the recomputation; ad_67@scope_1344: creative condition met per inspection; creative inspections (inspect_creative_local): ad_67=yes, ad_68=no; 2 creative rec(s): ad_67 served creative image as served; ad_68 served creative image as served
- Decision: ad_67@scope_1344 $145 / scope cap $145 / sec 5.00% <= 8; unallocated $0 of $145

### case_582 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 4 scopes (2 eligible); 4 ad×scope retrieved at 2026-05-23; 15 refs (scope 4, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2328, outcome-report_4889, secondary-report_2344, delivery_2329, outcome-report_4891, secondary-report_2345
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_72@scope_1347 $150 / scope cap $150 / sec 7.50% <= 10; unallocated $0 of $150

### case_584 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-25; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1882, outcome-report_3957, secondary-report_1951, delivery_1883, outcome-report_3959, secondary-report_1952
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_42@scope_1033 $80 / scope cap $80 / limit ad-limit_457 $80 / sec 6.25% <= 10; ad_42@scope_1034 $35 / scope cap $35 / sec 7.25% <= 10; unallocated $45 of $160

### case_585 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-15; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1886, outcome-report_3966, secondary-report_1955, delivery_1885, outcome-report_3964, secondary-report_1954
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_118@scope_1035 $75 / scope cap $75 / limit ad-limit_458 $75 / sec 6.67% <= 10; ad_118@scope_1036 $35 / scope cap $35 / sec 7.28% <= 10; unallocated $40 of $150

### case_586 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-24; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1287, outcome-report_2708, secondary-report_1356, delivery_1288, outcome-report_2707, secondary-report_1357
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_75@scope_638 $139 / limit ad-limit_728 $139 / sec 15.66% <= 18; unallocated $16 of $155

### case_587 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/fanout.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-04-11; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2332, outcome-report_4897, secondary-report_2347, delivery_2333, outcome-report_4899, secondary-report_2348
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_58@scope_1351 $135 / scope cap $135 / sec 10.42% <= 12; unallocated $0 of $135

### case_588 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-09-25; 21 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2337, outcome-report_5273, secondary-report_2351, delivery_2336, outcome-report_5272, secondary-report_2350
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_588; 1 proposed; ad_218@scope_1353: creative condition met per inspection; creative inspections (inspect_creative_local): ad_218=yes, ad_219=no; 2 creative rec(s): ad_218 placement condition image as served; ad_219 placement condition image as served
- Decision: ad_218@scope_1353 $125 / scope cap $125 / limit ad-limit_934 $125 / sec 7.14% <= 10; unallocated $0 of $125

### case_589 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-12-17; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1888, outcome-report_3971, secondary-report_1957, delivery_1889, outcome-report_3973, secondary-report_1958
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_1037 $125 / scope cap $125 / limit ad-limit_461 $125 / sec 5.19% <= 8; unallocated $0 of $125

### case_590 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-08-29; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1290, outcome-report_2712, secondary-report_1359, delivery_1291, outcome-report_2714, secondary-report_1360
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_640 $120 / scope cap $120 / sec 10.00% <= 10; unallocated $0 of $120

### case_591 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-06-18; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1891, outcome-report_3977, secondary-report_1960, delivery_1890, outcome-report_3975, secondary-report_1959
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_124@scope_1039 $77 / scope cap $77 / limit ad-limit_464 $77 / sec 5.56% <= 8; ad_124@scope_1040 $35 / scope cap $35 / sec 4.55% <= 8; unallocated $43 of $155

### case_592 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-04-22; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_792, outcome-report_1583, secondary-report_861, delivery_794, outcome-report_1587, secondary-report_863
- Reasoning: metrics 3/3 entries match the recomputation; priced test $56 vs available $57, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_75@scope_315 $69 / scope cap $103 / limit ad-limit_52 $69 / sec 16.00% <= 18; ad_76@scope_316 $78 / scope cap $78 / sec 15.22% <= 18; unallocated $57 of $204

### case_593 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-11-14; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1893, outcome-report_3982, secondary-report_1962, delivery_1894, outcome-report_3984, secondary-report_1963
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_1041 $130 / scope cap $130 / sec 10.22% <= 12; unallocated $0 of $130

### case_595 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-21; 18 refs (ad 5, scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1); e.g. delivery_2339, outcome-report_4912, secondary-report_2353, delivery_2340, outcome-report_4914, secondary-report_2354
- Reasoning: metrics 2/2 entries match the recomputation; ad_71@scope_1355: creative condition met per inspection; creative inspections (inspect_creative_local): ad_71=yes, ad_72=no; 2 creative rec(s): ad_71 served creative image as served; ad_72 served creative image as served
- Decision: ad_71@scope_1355 $150 / scope cap $150 / sec 7.69% <= 10; unallocated $0 of $150

### case_596 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-03-27; 17 refs (delivery 4, outcome 4, scope 3, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_578, outcome-report_1212, secondary-report_669, delivery_577, outcome-report_1210, secondary-report_668
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_596; 1 proposed
- Decision: ad_41@scope_162 $160 / scope cap $160 / sec 8.70% <= 10; unallocated $0 of $160

### case_597 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/target.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-12-16; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1293, outcome-report_2720, secondary-report_1362, delivery_1294, outcome-report_2719, secondary-report_1363
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_11@scope_642 $62 / scope cap $125 / limit ad-limit_125 $62 / sec 3.54% <= 6; unallocated $63 of $125

### case_598 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/dailyobjects.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-13; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, ad 2, case 1, brief 1, limit 1); e.g. delivery_774, outcome-report_1547, secondary-report_843, delivery_776, outcome-report_1551, secondary-report_845
- Reasoning: metrics 3/3 entries match the recomputation; priced test $56 vs available $65, fits=True; comparisons: none analyzed; 1 proposed
- Decision: ad_33@scope_303 $60 / scope cap $106 / limit ad-limit_34 $60 / sec 6.38% <= 10; ad_34@scope_304 $82 / scope cap $82 / sec 6.82% <= 10; unallocated $65 of $207

### case_599 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/fanout.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-09; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2342, outcome-report_4918, secondary-report_2356, delivery_2343, outcome-report_4920, secondary-report_2357
- Reasoning: metrics 2/2 entries match the recomputation; ad_58@scope_1358: creative condition met per inspection; creative inspections (inspect_creative_local): ad_58=yes, ad_61=no; 2 creative rec(s): ad_58 calendar-first text proof with no checklist "Schedule a test post
Open on the calendar" with NONE attached; ad_61 no checklist "Scheduling checklist"
- Decision: ad_58@scope_1358 $135 / scope cap $135 / sec 9.68% <= 12; unallocated $0 of $135

### case_600 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-15; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2458, outcome-report_5152, secondary-report_2469, delivery_2456, outcome-report_5148, secondary-report_2467
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_63@scope_1445 $50 / scope cap $140 / limit ad-limit_610 $50 / sec 2.80% <= 5; ad_64@scope_1446 $80 / limit ad-limit_611 $80 / sec 2.65% <= 5; unallocated $10 of $140

### case_601 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/starbucks.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-06; 13 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2346, outcome-report_4926, secondary-report_2360, delivery_2345, outcome-report_4924, secondary-report_2359
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_13@scope_1361 $130 / scope cap $130 / sec 6.52% <= 10; unallocated $0 of $130

### case_602 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/linkedin.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-08-28; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1905, outcome-report_4006, secondary-report_1974, delivery_1906, outcome-report_4008, secondary-report_1975
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_131@scope_1047 $120 / scope cap $120 / sec 4.88% <= 10; unallocated $0 of $120

### case_603 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-12-19; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1911, outcome-report_4018, secondary-report_1980, delivery_1912, outcome-report_4020, secondary-report_1981
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_67@scope_1050 $145 / scope cap $145 / sec 5.35% <= 8; unallocated $0 of $145

### case_604 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (2 eligible); 3 ad×scope retrieved at 2026-05-21; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1295, outcome-report_2726, secondary-report_1364, delivery_1296, outcome-report_2725, secondary-report_1365
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_71@scope_644 $150 / sec 6.67% <= 10; unallocated $0 of $150

### case_605 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/red-bull.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-12-17; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1917, outcome-report_4030, secondary-report_1986, delivery_1918, outcome-report_4032, secondary-report_1987
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_68@scope_1053 $72 / scope cap $72 / limit ad-limit_467 $72 / sec 5.45% <= 8; ad_68@scope_1054 $35 / scope cap $35 / sec 5.88% <= 8; unallocated $38 of $145

### case_606 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/barnes-and-noble.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-12-20; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2349, outcome-report_4933, secondary-report_2362, delivery_2350, outcome-report_4935, secondary-report_2363
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_50@scope_1364 $125 / scope cap $125 / sec 4.44% <= 8; unallocated $0 of $125

### case_607 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 3 scopes (1 eligible); 4 ad×scope retrieved at 2026-11-08; 14 refs (scope 3, delivery 3, outcome 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_2353, outcome-report_4941, secondary-report_2365, delivery_2354, outcome-report_4943, secondary-report_2366
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_1367 $155 / scope cap $155 / sec 5.41% <= 8; unallocated $0 of $155

### case_608 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/att.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-03-14; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1920, outcome-report_4037, secondary-report_1989, delivery_1921, outcome-report_4039, secondary-report_1990
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_29@scope_1056 $145 / scope cap $145 / sec 7.47% <= 10; unallocated $0 of $145

### case_609 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-11; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1298, outcome-report_2732, secondary-report_1367, delivery_1299, outcome-report_2731, secondary-report_1368
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_140@scope_646 $65 / scope cap $130 / limit ad-limit_126 $65 / sec 9.82% <= 12; unallocated $65 of $130

### case_610 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/bose.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-06-19; 17 refs (ad 5, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2357, outcome-report_4950, secondary-report_2368, delivery_2358, outcome-report_4952, secondary-report_2369
- Reasoning: metrics 2/2 entries match the recomputation; ad_123@scope_1369: creative condition met per inspection; creative inspections (inspect_creative_local): ad_123=yes, ad_124=no; 2 creative rec(s): ad_123 served creative image as served; ad_124 served creative image as served
- Decision: ad_123@scope_1369 $155 / scope cap $155 / sec 5.00% <= 8; unallocated $0 of $155

### case_611 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/cursor.md; 3 scopes (2 eligible); 6 ad×scope retrieved at 2026-10-09; 22 refs (delivery 6, outcome 6, secondary 4, scope 3, case 1, brief 1, ad 1); e.g. delivery_1926, outcome-report_4049, secondary-report_1995, delivery_1927, outcome-report_4051, secondary-report_1996
- Reasoning: metrics 4/4 entries match the recomputation
- Decision: ad_135@scope_1058 $125 / scope cap $125 / sec 10.34% <= 12; unallocated $0 of $125

### case_612 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/att.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-03-13; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2360, outcome-report_5228, secondary-report_2371, delivery_2361, outcome-report_5229, secondary-report_2372
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_612; 1 proposed; ad_197@scope_1371: creative condition met per inspection; creative inspections (inspect_creative_local): ad_196=no, ad_197=yes; 3 creative rec(s): ad_197 video opening 00:10.3–00:11.6; ad_196 placement condition 00:01.7–00:05.4
- Decision: ad_197@scope_1371 $145 / scope cap $145 / limit ad-limit_802 $145 / sec 6.45% <= 10; unallocated $0 of $145

### case_613 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/lovable.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-02-07; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_672, outcome-report_1400, secondary-report_767, delivery_673, outcome-report_1402, secondary-report_768
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_613; 0 proposed
- Decision: ad_180@scope_225 $145 / scope cap $145 / sec 9.38% <= 10; unallocated $0 of $145

### case_614 — WARN
objective.idle_budget: $19 left unallocated while fundable ad_23@scope_1373 still had $19 room (plan excluded it: creative condition (ad-limit_683) not met: a competing creative matches the condition clearly better; matched gift, presenter, purple)
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/cadbury.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-12-11; 26 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2363, outcome-report_4962, secondary-report_2374, delivery_2364, outcome-report_4964, secondary-report_2375
- Reasoning: metrics 2/2 entries match the recomputation; ad_21@scope_1373: creative condition met per inspection; creative inspections (inspect_creative_local): ad_21=yes, ad_23=no; 3 creative rec(s): ad_21 video opening 00:03.3–00:04.8; ad_21 placement condition 00:00–00:06.1
- Decision: ad_21@scope_1373 $116 / scope cap $135 / limit ad-limit_680 $116 / sec 5.00% <= 8; unallocated $19 of $135 | issues: [WARN] $19 left unallocated while fundable ad_23@scope_1373 still had $19 room (plan excluded it: creative condition (ad-limit_683) not met: a competing creative matches the condition clearly better; matched gift, presenter, purple)

### case_617 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/nike.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-09-24; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1940, outcome-report_4078, secondary-report_2009, delivery_1941, outcome-report_4080, secondary-report_2010
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_92@scope_1066 $125 / scope cap $125 / limit ad-limit_470 $125 / sec 7.41% <= 10; unallocated $0 of $125

### case_618 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/samsung.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-03-24; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2459, outcome-report_5154, secondary-report_2470, delivery_2461, outcome-report_5158, secondary-report_2472
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_41@scope_1447 $95 / limit ad-limit_614 $95 / sec 5.56% <= 10; ad_42@scope_1448 $65 / scope cap $135 / limit ad-limit_615 $90 / sec 6.67% <= 10; unallocated $0 of $160

### case_619 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-07-01; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1300, outcome-report_2737, secondary-report_1369, delivery_1301, outcome-report_2736, secondary-report_1370
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_82@scope_647 $80 / scope cap $160 / limit ad-limit_127 $80 / sec 7.53% <= 10; unallocated $80 of $160

### case_620 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/draftkings.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-09-16; 16 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1942, outcome-report_4082, secondary-report_2011, delivery_1943, outcome-report_4084, secondary-report_2012
- Reasoning: metrics 3/3 entries match the recomputation
- Decision: ad_64@scope_1068 $70 / scope cap $70 / limit ad-limit_474 $70 / sec 2.61% <= 5; ad_64@scope_1069 $35 / scope cap $35 / sec 1.89% <= 5; unallocated $35 of $140

### case_621 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-17; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1302, outcome-report_2743, secondary-report_1371, delivery_1303, outcome-report_2741, secondary-report_1372
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_85@scope_648 $120 / scope cap $120 / sec 7.08% <= 10; unallocated $0 of $120

### case_622 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-10-15; 13 refs (scope 2, delivery 2, outcome 2, secondary 2, limit 2, case 1, brief 1, ad 1); e.g. delivery_1945, outcome-report_4089, secondary-report_2014, delivery_1946, outcome-report_4091, secondary-report_2015
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_97@scope_1070 $130 / scope cap $130 / limit ad-limit_476 $130 / sec 6.12% <= 10; unallocated $0 of $130

### case_624 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/jbl.md; 3 scopes (1 eligible); 6 ad×scope retrieved at 2026-07-17; 20 refs (delivery 6, outcome 6, scope 3, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1949, outcome-report_4097, secondary-report_2018, delivery_1950, outcome-report_4099, secondary-report_2019
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_117@scope_1074 $150 / scope cap $150 / sec 7.62% <= 10; unallocated $0 of $150

### case_625 — WARN
objective.idle_budget: $27 left unallocated while fundable ad_75@scope_1375 still had $27 room (plan excluded it: creative condition (ad-limit_695) not met: CTA must be “Book Now”; this ad uses “learn more”)
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-24; 20 refs (limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1); e.g. delivery_2366, outcome-report_4968, secondary-report_2377, delivery_2367, outcome-report_4970, secondary-report_2378
- Reasoning: metrics 2/2 entries match the recomputation; ad_76@scope_1375: creative condition met per inspection; creative inspections (inspect_creative_local): ad_75=no, ad_76=yes; 2 creative rec(s): ad_75 placement condition image as served; ad_76 placement condition image as served
- Decision: ad_76@scope_1375 $128 / scope cap $155 / limit ad-limit_692 $128 / sec 14.29% <= 18; unallocated $27 of $155 | issues: [WARN] $27 left unallocated while fundable ad_75@scope_1375 still had $27 room (plan excluded it: creative condition (ad-limit_695) not met: CTA must be “Book Now”; this ad uses “learn more”)

### case_626 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-07-03; 17 refs (limit 4, delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1304, outcome-report_2748, secondary-report_1373, delivery_1305, outcome-report_2747, secondary-report_1374
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_81@scope_649 $160 / scope cap $160 / limit ad-limit_758 $160 / sec 8.00% <= 10; unallocated $0 of $160

### case_627 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → inspect_creative_local → inspect_creative_local → inspect_creative → inspect_creative → combine_creative_verdicts → plan → get_ab_tests → get_video_segments; brief campaign_briefs/github.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-13; 27 refs (segment 6, limit 5, delivery 3, outcome 3, ad 3, scope 2, secondary 2, case 1, brief 1, ab 1); e.g. delivery_2369, outcome-report_5240, secondary-report_2380, delivery_2370, outcome-report_5241, secondary-report_2381
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_627; 1 proposed; ad_203@scope_1377: creative condition met per inspection; creative inspections (inspect_creative_local): ad_202=no, ad_203=yes; 3 creative rec(s): ad_203 video opening 00:10.8–00:11.6; ad_202 placement condition 00:02.7–00:06.2
- Decision: ad_203@scope_1377 $130 / scope cap $130 / limit ad-limit_838 $130 / sec 8.16% <= 12; unallocated $0 of $130

### case_628 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amazon.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-07-01; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2462, outcome-report_5160, secondary-report_2473, delivery_2464, outcome-report_5164, secondary-report_2475
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_81@scope_1449 $60 / scope cap $160 / limit ad-limit_618 $60 / sec 6.67% <= 10; ad_82@scope_1450 $90 / scope cap $100 / limit ad-limit_619 $90 / sec 7.89% <= 10; unallocated $10 of $160

### case_629 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (2 eligible); 2 ad×scope retrieved at 2026-04-23; 14 refs (limit 3, scope 2, delivery 2, outcome 2, secondary 2, case 1, brief 1, ad 1); e.g. delivery_1955, outcome-report_4109, secondary-report_2024, delivery_1956, outcome-report_4111, secondary-report_2025
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_76@scope_1078 $77 / scope cap $130 / limit ad-limit_486 $77 / sec 15.07% <= 18; unallocated $78 of $155

### case_631 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/puma.md; 2 scopes (2 eligible); 3 ad×scope retrieved at 2026-10-14; 17 refs (delivery 3, outcome 3, secondary 3, scope 2, limit 2, ad 2, case 1, brief 1); e.g. delivery_2465, outcome-report_5166, secondary-report_2476, delivery_2467, outcome-report_5170, secondary-report_2478
- Reasoning: metrics 3/3 entries match the recomputation; comparisons: none analyzed; 1 proposed
- Decision: ad_97@scope_1451 $80 / limit ad-limit_622 $80 / sec 7.69% <= 10; ad_98@scope_1452 $50 / scope cap $110 / limit ad-limit_623 $75 / sec 6.76% <= 10; unallocated $0 of $130

### case_632 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/renault.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-04-25; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_626, outcome-report_1308, secondary-report_719, delivery_625, outcome-report_1306, secondary-report_718
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_632; 0 proposed
- Decision: ad_168@scope_194 $155 / scope cap $155 / sec 17.14% <= 18; unallocated $0 of $155

### case_634 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/apple.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-04; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1310, outcome-report_2761, secondary-report_1379, delivery_1311, outcome-report_2759, secondary-report_1380
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_37@scope_653 $155 / sec 6.19% <= 8; unallocated $0 of $155

### case_635 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/github.md; 1 scopes (1 eligible); 2 ad×scope retrieved at 2026-11-11; 11 refs (delivery 2, outcome 2, secondary 2, case 1, brief 1, scope 1, limit 1, ad 1); e.g. delivery_1312, outcome-report_2766, secondary-report_1381, delivery_1313, outcome-report_2764, secondary-report_1382
- Reasoning: metrics 2/2 entries match the recomputation
- Decision: ad_139@scope_654 $130 / scope cap $130 / sec 10.53% <= 12; unallocated $0 of $130

### case_638 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-22; 17 refs (delivery 4, outcome 4, secondary 3, scope 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_2469, delivery_2470, outcome-report_5174, outcome-report_5176, secondary-report_2480, secondary-report_2481
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_638; 1 proposed
- Decision: ad_188@scope_1453 $150 / scope cap $150 / sec 8.41% <= 10; unallocated $0 of $150

### case_639 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/amul.md; 3 scopes (1 eligible); 3 ad×scope retrieved at 2026-05-22; 18 refs (delivery 4, outcome 4, scope 3, secondary 3, case 1, brief 1, ad 1, ab 1); e.g. delivery_2473, delivery_2475, outcome-report_5182, outcome-report_5186, secondary-report_2484, secondary-report_2486
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_639; 1 proposed
- Decision: ad_188@scope_1455 $150 / scope cap $150 / sec 8.41% <= 10; unallocated $0 of $150

### case_640 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_2477, outcome-report_5190, secondary-report_2488, delivery_2476, outcome-report_5188, secondary-report_2487
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_640; 0 proposed
- Decision: ad_189@scope_1458 $120 / scope cap $120 / sec 9.09% <= 10; unallocated $0 of $120

### case_641 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/flipkart.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-11-20; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_2480, outcome-report_5196, secondary-report_2491, delivery_2479, outcome-report_5194, secondary-report_2490
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_641; 0 proposed
- Decision: ad_190@scope_1460 $120 / scope cap $120 / sec 8.85% <= 10; unallocated $0 of $120

### case_642 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-24; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_2482, outcome-report_5200, secondary-report_2493, delivery_2483, outcome-report_5202, secondary-report_2494
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_642; 0 proposed
- Decision: ad_107@scope_1462 $140 / scope cap $140 / sec 0.99% <= 2; unallocated $0 of $140

### case_643 — PASS
All structural, evidence, metric and decision checks agree with the independent recomputation.
- Evidence: trace steps: get_brief → get_case_scopes → query_performance → get_ad_limits → interpret_request → plan → get_ab_tests; brief campaign_briefs/stripe.md; 2 scopes (1 eligible); 3 ad×scope retrieved at 2026-10-24; 14 refs (delivery 3, outcome 3, scope 2, secondary 2, case 1, brief 1, ad 1, ab 1); e.g. delivery_2485, outcome-report_5206, secondary-report_2496, delivery_2486, outcome-report_5208, secondary-report_2497
- Reasoning: metrics 2/2 entries match the recomputation; comparisons: ab-test_643; 0 proposed
- Decision: ad_107@scope_1464 $140 / scope cap $140 / sec 0.99% <= 2; unallocated $0 of $140
