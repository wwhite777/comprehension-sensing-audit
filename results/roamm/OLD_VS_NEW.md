# ROAMM page analyses with the article and page key

The original run-and-page analysis reproduced before article linkage. All 900 numerical comparisons matched the archives exactly. The replay refitted all five item-dependent pipelines and used the archived scores for exempt models. All 2,200 page records then matched one-to-one. The old column records the estimates printed for the earlier analysis. An asterisk marks additional detail from that analysis’s frozen records.

A training row’s difficulty uses all training readers in A, the other training readers in B, and readers outside its own fold in C. **C0 is primary.** The final column gives the minimum and maximum across C seeds 0–4 for each displayed field. “= C0” denotes identical values for all five seeds. Brackets give 95% reader-bootstrap intervals. Test rows always use all 43 training readers. Residual gaze subtracts the training readers’ item mean before standardization. AUC denotes area under the receiver operating characteristic curve within each reader. LR denotes logistic regression and GB denotes gradient boosting.

| Reported quantity | Old run and page | Article and page, A | B | C0 | C0–C4 range |
|---|---|---|---|---|---|
| **Main Table 4, Figure 2 and page-ranking prose** | | | | | |
| Difficulty AUC / raw chance p (Table 4) | 0.531 / 0.078 | 0.72520 / 1.1369e-13 | 0.72520 / 1.1369e-13 | 0.72520 / 1.1369e-13 | = C0 |
| Gaze AUC / raw chance p, saved comparator | 0.579 / <.001 | 0.57925 / 2.1236e-06 | 0.57925 / 2.1236e-06 | 0.57925 / 2.1236e-06 | = C0 |
| Fixed combined AUC, Table 4 interval (bootstrap seed 0) | 0.570 [0.541, 0.601] | 0.7245 [0.7056, 0.7432] | 0.7234 [0.7040, 0.7425] | 0.7229 [0.7036, 0.7419] | 0.7225…0.7234 [0.7032…0.7041, 0.7415…0.7425] |
| Fixed combined minus difficulty / raw paired p (Table 4) | +0.039 / 0.002 | -0.00073 / 0.66378 | -0.00177 / 0.69863 | -0.00226 / 0.82452 | -0.00268…-0.00176 / 0.82175…0.94934 |
| Gaze alone minus difficulty / raw paired p (Fig. 2b, pp. 37, 42) | +0.048 [0.004, 0.094] / 0.056 | -0.14595 [-0.18027, -0.11117] / 3.1727e-09 | -0.14595 [-0.18027, -0.11117] / 3.1727e-09 | -0.14595 [-0.18027, -0.11117] / 3.1727e-09 | = C0 |
| **Supplementary Table S-2 absolute AUCs with seed-42 intervals (difficulty also appears in Fig. 2a)** | | | | | |
| Material difficulty | 0.5308 [0.5009, 0.5620] | 0.7252 [0.7068, 0.7434] | 0.7252 [0.7068, 0.7434] | 0.7252 [0.7068, 0.7434] | = C0 |
| Fixed gaze + difficulty LR | 0.5698 [0.5406, 0.6008] | 0.7245 [0.7060, 0.7434] | 0.7234 [0.7048, 0.7427] | 0.7229 [0.7042, 0.7422] | 0.7225…0.7234 [0.7038…0.7047, 0.7418…0.7427] |
| Fixed residual gaze + difficulty LR | 0.5734 [0.5446, 0.6038] | 0.7228 [0.7041, 0.7419] | 0.7217 [0.7028, 0.7410] | 0.7217 [0.7027, 0.7412] | 0.7211…0.7217 [0.7020…0.7028, 0.7404…0.7412] |
| Fixed residual gaze LR | 0.5749 [0.5445, 0.6060] | 0.5573 [0.5276, 0.5879] | 0.5573 [0.5276, 0.5879] | 0.5573 [0.5276, 0.5879] | = C0 |
| Tuned residual gaze + difficulty LR | 0.5668 [0.5388, 0.5952] | 0.7235 [0.7050, 0.7426] | 0.7225 [0.7038, 0.7419] | 0.7226 [0.7039, 0.7420] | 0.7220…0.7231 [0.7029…0.7042, 0.7418…0.7428] |
| **Main Table 8 and Fig. 2b. Paired ΔAUC [interval] / raw p / Holm p** | | | | | |
| Tuned high-dimensional fusion LR − gaze LR | -0.036 [-0.063, -0.010] / 0.0026081* / 0.0104 | -0.03588 [-0.06266, -0.01011] / 0.0026081 / 0.015649 | -0.03588 [-0.06266, -0.01011] / 0.0026081 / 0.015649 | -0.03588 [-0.06266, -0.01011] / 0.0026081 / 0.015649 | = C0 |
| Tuned high-dimensional fusion GB − gaze GB | -0.045 [-0.069, -0.020] / 0.0007884* / 0.0055 | -0.04493 [-0.06910, -0.01984] / 0.0007884 / 0.0063072 | -0.04493 [-0.06910, -0.01984] / 0.0007884 / 0.0063072 | -0.04493 [-0.06910, -0.01984] / 0.0007884 / 0.0063072 | = C0 |
| Tuned compact fusion LR − gaze LR | -0.002 [-0.014, +0.009] / 0.80706* / 1.0000 | -0.00206 [-0.01446, 0.00915] / 0.80706 / 1 | -0.00206 [-0.01446, 0.00915] / 0.80706 / 1 | -0.00206 [-0.01446, 0.00915] / 0.80706 / 1 | = C0 |
| Fixed compact fusion LR − gaze LR | -0.001 [-0.014, +0.010] / 0.91536* / 1.0000 | -0.00111 [-0.01364, 0.01018] / 0.91536 / 1 | -0.00111 [-0.01364, 0.01018] / 0.91536 / 1 | -0.00111 [-0.01364, 0.01018] / 0.91536 / 1 | = C0 |
| Fixed gaze + difficulty − difficulty | +0.039 [+0.014, +0.064] / 0.0017729* / 0.0089 | -0.00073 [-0.01076, 0.00766] / 0.66378 / 1 | -0.00177 [-0.01365, 0.00825] / 0.69863 / 1 | -0.00226 [-0.01436, 0.00796] / 0.82452 / 1 | -0.00268…-0.00176 [-0.01473…-0.01383, 0.00741…0.00845] / 0.82175…0.94934 / 1 |
| Fixed residual gaze + difficulty − difficulty | +0.043 [+0.017, +0.068] / 0.00094178* / 0.0057 | -0.00244 [-0.01320, 0.00656] / 0.92178 / 1 | -0.00353 [-0.01578, 0.00671] / 0.98603 / 1 | -0.00348 [-0.01592, 0.00717] / 0.98603 / 1 | -0.00409…-0.00348 [-0.01658…-0.01592, 0.00637…0.00727] / 0.83736…0.98603 / 1 |
| Tuned residual gaze + difficulty − difficulty | +0.036 [+0.002, +0.070] / 0.040878* / 0.1226 | -0.00171 [-0.01194, 0.00709] / 0.77941 / 1 | -0.00267 [-0.01482, 0.00759] / 0.86697 / 1 | -0.00261 [-0.01471, 0.00774] / 0.93096 / 1 | -0.00318…-0.00208 [-0.01577…-0.01465, 0.00740…0.00871] / 0.77711…0.94015 / 1 |
| Fixed residual gaze − chance | +0.075 [+0.045, +0.106] / 3.4286e-05* / 0.0003 | 0.05735 [0.02762, 0.08794] / 0.0011299 / 0.0079092 | 0.05735 [0.02762, 0.08794] / 0.0011299 / 0.0079092 | 0.05735 [0.02762, 0.08794] / 0.0011299 / 0.0079092 | = C0 |
| **Supplementary Table S-7. Paired ΔAUC [interval] / raw p / Holm p, by ratio definition** | | | | | |
| Tuned high-dimensional fusion LR − gaze LR (frozen) | -0.035880 [-0.062665, -0.010107] / 0.0026080977 / 0.010432391 | -0.035880 [-0.062665, -0.010107] / 0.0026080977 / 0.015648586 | -0.035880 [-0.062665, -0.010107] / 0.0026080977 / 0.015648586 | -0.035880 [-0.062665, -0.010107] / 0.0026080977 / 0.015648586 | = C0 |
| Tuned high-dimensional fusion LR − gaze LR (unfloored) | -0.032912 [-0.058942, -0.007745] / 0.0068347717 / 0.027339087 | -0.032912 [-0.058942, -0.007745] / 0.0068347717 / 0.04100863 | -0.032912 [-0.058942, -0.007745] / 0.0068347717 / 0.04100863 | -0.032912 [-0.058942, -0.007745] / 0.0068347717 / 0.04100863 | = C0 |
| Tuned high-dimensional fusion GB − gaze GB (frozen) | -0.044927 [-0.069100, -0.019840] / 0.00078839641 / 0.0055187748 | -0.044927 [-0.069100, -0.019840] / 0.00078839641 / 0.0063071712 | -0.044927 [-0.069100, -0.019840] / 0.00078839641 / 0.0063071712 | -0.044927 [-0.069100, -0.019840] / 0.00078839641 / 0.0063071712 | = C0 |
| Tuned high-dimensional fusion GB − gaze GB (unfloored) | -0.041606 [-0.067509, -0.014708] / 0.0016967596 / 0.010180558 | -0.041606 [-0.067509, -0.014708] / 0.0016967596 / 0.011877317 | -0.041606 [-0.067509, -0.014708] / 0.0016967596 / 0.011877317 | -0.041606 [-0.067509, -0.014708] / 0.0016967596 / 0.011877317 | = C0 |
| Tuned compact fusion LR − gaze LR (frozen) | -0.002058 [-0.014457, 0.009153] / 0.80706397 / 1 | -0.002058 [-0.014457, 0.009153] / 0.80706397 / 1 | -0.002058 [-0.014457, 0.009153] / 0.80706397 / 1 | -0.002058 [-0.014457, 0.009153] / 0.80706397 / 1 | = C0 |
| Tuned compact fusion LR − gaze LR (unfloored) | -0.000312 [-0.010713, 0.009823] / 0.82906539 / 1 | -0.000312 [-0.010713, 0.009823] / 0.82906539 / 1 | -0.000312 [-0.010713, 0.009823] / 0.82906539 / 1 | -0.000312 [-0.010713, 0.009823] / 0.82906539 / 1 | = C0 |
| Fixed compact fusion LR − gaze LR (frozen) | -0.001109 [-0.013640, 0.010176] / 0.91535847 / 1 | -0.001109 [-0.013640, 0.010176] / 0.91535847 / 1 | -0.001109 [-0.013640, 0.010176] / 0.91535847 / 1 | -0.001109 [-0.013640, 0.010176] / 0.91535847 / 1 | = C0 |
| Fixed compact fusion LR − gaze LR (unfloored) | 0.001070 [-0.009704, 0.011339] / 0.61629013 / 1 | 0.001070 [-0.009704, 0.011339] / 0.61629013 / 1 | 0.001070 [-0.009704, 0.011339] / 0.61629013 / 1 | 0.001070 [-0.009704, 0.011339] / 0.61629013 / 1 | = C0 |
| Fixed gaze + difficulty − difficulty (frozen) | 0.038943 [0.014276, 0.063555] / 0.0017728529 / 0.0088642646 | -0.000726 [-0.010758, 0.007661] / 0.66378144 / 1 | -0.001770 [-0.013646, 0.008251] / 0.69862676 / 1 | -0.002262 [-0.014360, 0.007958] / 0.82451535 / 1 | -0.002681…-0.001756 [-0.014728…-0.013827, 0.007405…0.008454] / 0.82174952…0.9493406 / 1 |
| Fixed gaze + difficulty − difficulty (unfloored) | 0.038943 [0.014276, 0.063555] / 0.0017728529 / 0.010180558 | -0.000726 [-0.010758, 0.007661] / 0.66378144 / 1 | -0.001770 [-0.013646, 0.008251] / 0.69862676 / 1 | -0.002262 [-0.014360, 0.007958] / 0.82451535 / 1 | -0.002681…-0.001756 [-0.014728…-0.013827, 0.007405…0.008454] / 0.82174952…0.9493406 / 1 |
| Fixed residual gaze + difficulty − difficulty (frozen) | 0.042565 [0.017159, 0.067887] / 0.00094178105 / 0.0056506863 | -0.002439 [-0.013204, 0.006561] / 0.92177976 / 1 | -0.003535 [-0.015779, 0.006712] / 0.98603339 / 1 | -0.003485 [-0.015917, 0.007170] / 0.98603339 / 1 | -0.004090…-0.003480 [-0.016579…-0.015917, 0.006367…0.007273] / 0.83735791…0.98603339 / 1 |
| Fixed residual gaze + difficulty − difficulty (unfloored) | 0.042565 [0.017159, 0.067887] / 0.00094178105 / 0.0065924674 | -0.002439 [-0.013204, 0.006561] / 0.92177976 / 1 | -0.003535 [-0.015779, 0.006712] / 0.98603339 / 1 | -0.003485 [-0.015917, 0.007170] / 0.98603339 / 1 | -0.004090…-0.003480 [-0.016579…-0.015917, 0.006367…0.007273] / 0.83735791…0.98603339 / 1 |
| Tuned residual gaze + difficulty − difficulty (frozen) | 0.035957 [0.001951, 0.070168] / 0.040878038 / 0.12263411 | -0.001705 [-0.011944, 0.007091] / 0.77941075 / 1 | -0.002669 [-0.014823, 0.007590] / 0.86696521 / 1 | -0.002607 [-0.014712, 0.007740] / 0.9309581 / 1 | -0.003182…-0.002082 [-0.015768…-0.014648, 0.007404…0.008706] / 0.77710683…0.94014544 / 1 |
| Tuned residual gaze + difficulty − difficulty (unfloored) | 0.035957 [0.001951, 0.070168] / 0.040878038 / 0.12263411 | -0.001705 [-0.011944, 0.007091] / 0.77941075 / 1 | -0.002669 [-0.014823, 0.007590] / 0.86696521 / 1 | -0.002607 [-0.014712, 0.007740] / 0.9309581 / 1 | -0.003182…-0.002082 [-0.015768…-0.014648, 0.007404…0.008706] / 0.77710683…0.94014544 / 1 |
| Fixed residual gaze − chance (frozen) | 0.074919 [0.044530, 0.105952] / 3.4286129e-05 / 0.00027428903 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0079092438 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0079092438 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0079092438 | = C0 |
| Fixed residual gaze − chance (unfloored) | 0.074919 [0.044530, 0.105952] / 3.4286129e-05 / 0.00027428903 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0090391358 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0090391358 | 0.057349 [0.027622, 0.087936] / 0.001129892 / 0.0090391358 | = C0 |
| Same interval-sign class and Holm decision across ratio definitions | 8/8 | 8/8 | 8/8 | 8/8 | = C0 |
| **Main Table 11, Fig. 4a and selection prose. Five flags per reader** | | | | | |
| Material precision | 0.345 [0.273, 0.418] | 0.6545 [0.5955, 0.7091] | 0.6545 [0.5955, 0.7091] | 0.6545 [0.5955, 0.7091] | = C0 |
| Material coverage | 0.089 [0.072, 0.106]* | 0.1805 [0.1639, 0.1978] | 0.1805 [0.1639, 0.1978] | 0.1805 [0.1639, 0.1978] | = C0 |
| Material precision minus reader prevalence | -0.036 [-0.095, 0.021] | 0.2727 [0.2268, 0.3186] | 0.2727 [0.2268, 0.3186] | 0.2727 [0.2268, 0.3186] | = C0 |
| Gaze precision | 0.518 [0.455, 0.586] | 0.5182 [0.4545, 0.5864] | 0.5182 [0.4545, 0.5864] | 0.5182 [0.4545, 0.5864] | = C0 |
| Gaze coverage | 0.144 [0.125, 0.166]* | 0.1445 [0.1253, 0.1658] | 0.1445 [0.1253, 0.1658] | 0.1445 [0.1253, 0.1658] | = C0 |
| Gaze precision minus reader prevalence | +0.136 [0.075, 0.199] | 0.1364 [0.0755, 0.1986] | 0.1364 [0.0755, 0.1986] | 0.1364 [0.0755, 0.1986] | = C0 |
| Gaze precision minus material | +0.173 [0.091, 0.259] | -0.1364 [-0.2182, -0.0499] | -0.1364 [-0.2182, -0.0499] | -0.1364 [-0.2182, -0.0499] | = C0 |
| Gaze + difficulty precision | 0.505 [0.445, 0.568] | 0.7000 [0.6409, 0.7591] | 0.6909 [0.6318, 0.7500] | 0.6955 [0.6408, 0.7545] | 0.6955…0.7000 [0.6364…0.6409, 0.7545…0.7591] |
| Gaze + difficulty coverage | 0.137 [0.121, 0.153]* | 0.1951 [0.1747, 0.2193] | 0.1930 [0.1720, 0.2178] | 0.1953 [0.1746, 0.2194] | 0.1941…0.1966 [0.1731…0.1758, 0.2190…0.2207] |
| Gaze + difficulty precision minus reader prevalence | +0.123 [0.073, 0.174] | 0.3182 [0.2677, 0.3714] | 0.3091 [0.2564, 0.3650] | 0.3136 [0.2623, 0.3677] | 0.3136…0.3182 [0.2614…0.2668, 0.3677…0.3727] |
| Gaze + difficulty precision minus material | +0.159 [0.109, 0.214] | 0.0455 [0.0045, 0.0909] | 0.0364 [-0.0136, 0.0864] | 0.0409 [-0.0091, 0.0909] | 0.0409…0.0455 [-0.0091…-0.0045, 0.0909…0.1000] |
| Supplement §7, largest independent vs shared-stream interval endpoint difference across both corpora | 0.011 | 0.0111 | 0.0111 | 0.0111 | = C0 |
| Supplement §7, decision-relevant classifications differing on independent resampling | 0 | 0 | 0 | 0 | = C0 |
| **Main Table 12 and pp. 52–55. Training-risk 90th percentile transferred to the test reader** | | | | | |
| Material achieved fraction / prompted readers | 0.066 / 44/44 | 0.0882 / 44/44 | 0.1009 / 44/44 | 0.0955 / 44/44 | 0.0914…0.0955 / 44/44 |
| Material precision among prompted readers | 0.415 [0.317, 0.513]* | 0.6852 [0.6239, 0.7477] | 0.6625 [0.5977, 0.7254] | 0.6587 [0.5936, 0.7234] | 0.6511…0.6667 [0.5879…0.6045, 0.7133…0.7292] |
| Material same-population prevalence | 0.382 | 0.3818 | 0.3818 | 0.3818 | = C0 |
| Material precision minus same-population prevalence | 0.033 [−0.050, 0.118] | 0.3034 [0.2536, 0.3545] | 0.2807 [0.2329, 0.3306] | 0.2768 [0.2266, 0.3283] | 0.2693…0.2848 [0.2220…0.2371, 0.3188…0.3349] |
| Gaze achieved fraction / prompted readers | 0.098 / 33/44 | 0.0982 / 33/44 | 0.0982 / 33/44 | 0.0982 / 33/44 | = C0 |
| Gaze precision among prompted readers | 0.520 [0.428, 0.613]* | 0.5199 [0.4285, 0.6130] | 0.5199 [0.4285, 0.6130] | 0.5199 [0.4285, 0.6130] | = C0 |
| Gaze same-population prevalence | 0.387 | 0.3867 | 0.3867 | 0.3867 | = C0 |
| Gaze + difficulty achieved fraction / prompted readers | 0.099 / 40/44 | 0.0982 / 44/44 | 0.0977 / 44/44 | 0.0973 / 44/44 | 0.0941…0.0986 / 44/44 |
| Gaze + difficulty precision among prompted readers | 0.482 [0.384, 0.585]* | 0.7587 [0.6983, 0.8187] | 0.7749 [0.7101, 0.8391] | 0.7759 [0.7106, 0.8410] | 0.7759…0.7895 [0.7106…0.7250, 0.8410…0.8537] |
| Gaze + difficulty same-population prevalence | 0.392 | 0.3818 | 0.3818 | 0.3818 | = C0 |
| Achieved budget range across both corpora (%) | 6.6–9.9 | 6.88 to 9.82 | 6.88 to 10.09 | 6.88 to 9.82 | 6.88 to 9.82…9.86 |
| **Fig. 4b. Each reader’s material / combined precision; five flags per policy** | | | | | |
| s10014 | 0.4 / 0.4 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10052 | 0.2 / 0.4 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10059 | 0.4 / 0.6 | 0.6 / 0.8 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10073 | 0.4 / 0.4 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10081 | 0.2 / 0.4 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10084 | 0.4 / 0.4 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10085 | 0.4 / 0.4 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10089 | 0.2 / 0.4 | 0.8 / 1.0 | 0.8 / 1.0 | 0.8 / 1.0 | = C0 |
| s10094 | 0.2 / 0.2 | 0.4 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | = C0 |
| s10100 | 0.4 / 0.4 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | = C0 |
| s10103 | 0.2 / 0.2 | 0.8 / 1.0 | 0.8 / 1.0 | 0.8 / 1.0 | = C0 |
| s10110 | 0.4 / 0.6 | 0.4 / 0.6 | 0.4 / 0.6 | 0.4 / 0.6 | 0.4 / 0.6…0.8 |
| s10111 | 0.6 / 0.6 | 0.4 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | = C0 |
| s10115 | 0.4 / 0.4 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10117 | 0.8 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10121 | 0.8 / 0.6 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10125 | 0.0 / 0.6 | 0.8 / 0.6 | 0.8 / 0.6 | 0.8 / 0.6 | = C0 |
| s10138 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10139 | 0.0 / 0.2 | 0.2 / 0.2 | 0.2 / 0.2 | 0.2 / 0.4 | 0.2 / 0.2…0.4 |
| s10141 | 0.0 / 0.2 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10144 | 0.0 / 0.4 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10145 | 0.2 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | = C0 |
| s10148 | 0.4 / 0.6 | 0.8 / 0.6 | 0.8 / 0.4 | 0.8 / 0.4 | = C0 |
| s10153 | 0.2 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10156 | 0.2 / 0.4 | 0.6 / 1.0 | 0.6 / 1.0 | 0.6 / 1.0 | = C0 |
| s10158 | 0.0 / 0.4 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | = C0 |
| s10159 | 0.8 / 0.8 | 0.6 / 0.8 | 0.6 / 1.0 | 0.6 / 1.0 | = C0 |
| s10160 | 0.0 / 0.2 | 0.8 / 0.6 | 0.8 / 0.6 | 0.8 / 0.6 | = C0 |
| s10165 | 0.6 / 0.6 | 0.8 / 0.6 | 0.8 / 0.6 | 0.8 / 0.6 | = C0 |
| s10173 | 0.6 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10177 | 0.2 / 0.8 | 0.2 / 0.6 | 0.2 / 0.6 | 0.2 / 0.6 | = C0 |
| s10178 | 0.6 / 0.6 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10180 | 0.6 / 1.0 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10181 | 0.6 / 0.6 | 1.0 / 0.8 | 1.0 / 0.8 | 1.0 / 0.8 | = C0 |
| s10183 | 0.2 / 0.4 | 1.0 / 1.0 | 1.0 / 0.8 | 1.0 / 0.8 | = C0 |
| s10185 | 0.2 / 0.4 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10186 | 0.0 / 0.0 | 0.4 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | = C0 |
| s10188 | 0.4 / 0.6 | 0.8 / 1.0 | 0.8 / 1.0 | 0.8 / 1.0 | = C0 |
| s10192 | 0.4 / 0.6 | 0.6 / 0.8 | 0.6 / 0.8 | 0.6 / 0.8 | = C0 |
| s10195 | 0.8 / 1.0 | 0.8 / 0.8 | 0.8 / 0.8 | 0.8 / 0.8 | = C0 |
| s10196 | 0.4 / 0.6 | 0.4 / 0.4 | 0.4 / 0.4 | 0.4 / 0.4 | = C0 |
| s10197 | 0.0 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6 | 0.6 / 0.6…0.8 |
| s10200 | 0.4 / 0.4 | 0.4 / 0.2 | 0.4 / 0.2 | 0.4 / 0.2 | = C0 |
| s10202 | 0.4 / 0.6 | 1.0 / 0.8 | 1.0 / 0.8 | 1.0 / 0.8 | = C0 |

The seed-42 control interval in Table S-2 and the seed-0 absolute combined interval in Table 4 use different historical draws. The separate gaze-minus-difficulty interval replays the R4 random stream. The four fusion rows use saved reader AUCs in both versions of the Holm family. Raw and adjusted p-values appear for the planned tests. The transfer and five-flag analyses use bootstrap intervals. Asterisks on coverage and transfer precision mark archived intervals accompanying printed point estimates. The Figure 4b entries transcribe the plotted locations from the archived reader vectors.

## Interval classifications

- **Fixed gaze increment — does not survive.** Primary ΔAUC -0.0023 [-0.0144, +0.0080], raw p = 0.8245, Holm p = 1.0000. The interval includes zero under A, B and all five C seeds. For the 0.03 AUC margin, the classification is **below** under A, B and all five C seeds.
- **Fixed demeaned gaze increment — does not survive.** Primary ΔAUC -0.0035 [-0.0159, +0.0072], raw p = 0.9860, Holm p = 1.0000. The interval includes zero under A, B and all five C seeds. For the 0.03 AUC margin, the classification is **below** under A, B and all five C seeds.
- **Nested demeaned gaze increment — does not survive.** Primary ΔAUC -0.0026 [-0.0147, +0.0077], raw p = 0.9310, Holm p = 1.0000. The interval includes zero under A, B and all five C seeds. For the 0.03 AUC margin, the classification is **below** under A, B and all five C seeds.
- **Five flags, gaze minus material.** The positive precision advantage **does not survive**. The primary difference is -0.1364 [-0.2182, -0.0499]. The paired interval excludes zero on the negative side under A, B and all five C seeds. For the 0.10 precision margin, the classification is **below** under A, B and all five C seeds.
- **Five flags, gaze + difficulty minus material.** The positive precision advantage **survives in part**. The primary difference is +0.0409 [-0.0091, +0.0909]. The paired interval excludes zero on the positive side under A. The paired interval includes zero under B, C0, C1, C2, C3, C4. For the 0.10 precision margin, the classification is **unresolved** under C1, **below** under A, B, C0, C2, C3, C4.
  The upper bound for the combined policy at C seed 1 is exactly 0.10.

**Change to the paper’s claim.** Earlier readers’ answers on the same article page predict errors well enough that adding gaze shows no reliable improvement in page ranking, and material alone finds more errors than gaze alone at five flags per reader.

## Linkage and interpretation

Each local record matched exactly one public record on reader, run and page. Each article contributed 440 rows. Each of the 44 readers completed all ten pages of each of the five articles, in 36 distinct article orders. Twenty-eight orders occurred once and eight occurred twice. Each of the 50 items has 43 donor readers in every outer test fold under both keys. Old-key donors answered at the same run position and could have read different texts. New-key donors answered on the same article page. Training features use 43 donors in A, 42 in B and 34 or 35 in C. The nested inner training partition uses 34 or 35 readers, giving 33 or 34 other-reader donors in B and 27 or 28 in C. Article orders and their frequencies are in results_rekey.json under join.

Corrected material difficulty reaches AUC 0.7252 [0.7068, 0.7434], raw chance p = 1.14 × 10⁻¹³. Fixed demeaned gaze alone still ranks answers above chance, AUC 0.5573 [0.5276, 0.5879], Holm p = 0.00791. Its increment when difficulty is present has an interval spanning zero. Gaze alone minus difficulty reverses sign to −0.1460 [−0.1803, −0.1112]. The three C0 five-flag precisions are 0.6545 for material, 0.5182 for gaze and 0.6955 for their combination. These retrospective comparisons measure which answers would be flagged.

