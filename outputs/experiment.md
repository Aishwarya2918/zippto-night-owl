# Experiment readout

Users: free 21098, control 20902; sample ratio mismatch p=0.339

## Balance before launch

     covariate      free   control  std_diff      p
    pre orders    3.4076    3.4141   -0.0021 0.8257
       pre GMV 1961.7794 1972.9106   -0.0061 0.5337
   tenure days  253.6172  256.5688   -0.0255 0.0088
city Bengaluru    0.3439    0.3406    0.0069 0.4784
 city Gurugram    0.1767    0.1817   -0.0129 0.1853
city Hyderabad    0.1767    0.1785   -0.0048 0.6203
   city Mumbai    0.3027    0.2992    0.0077 0.4311

## Effects (95% CI)

                           metric  control     free     diff   ci_low  ci_high  lift_pct      p
night conversion (share of users)   0.2118   0.2153   0.0035  -0.0043   0.0114    1.6675 0.3773
            night orders per user   0.6501   0.7467   0.0966   0.0670   0.1262   14.8550 0.0000
                        night AOV 474.5427 475.5359   0.9932  -4.2066   6.1930    0.2093 0.7081
      night variable CM per order  61.9853  37.2584 -24.7269 -25.8681 -23.5857  -39.8916 0.0000
       night variable CM per user  40.2984  27.8211 -12.4774 -14.1554 -10.7993  -30.9625 0.0000
              day orders per user   3.4213   3.4539   0.0326  -0.0260   0.0912    0.9537 0.2752
              all orders per user   4.0714   4.2006   0.1292   0.0635   0.1949    3.1735 0.0001
       total variable CM per user 371.8357 364.3706  -7.4650 -13.7720  -1.1580   -2.0076 0.0203

## Novelty check: night orders per user by week

metric  control   free    diff  ci_low  ci_high  lift_pct      p
week 1   0.0794 0.1084  0.0290  0.0222   0.0358   36.5735 0.0000
week 2   0.0789 0.1003  0.0214  0.0149   0.0280   27.1882 0.0000
week 3   0.0851 0.0954  0.0103  0.0037   0.0169   12.0466 0.0023
week 4   0.0790 0.0904  0.0114  0.0051   0.0177   14.4234 0.0004
week 5   0.0801 0.0883  0.0082  0.0019   0.0145   10.1906 0.0112
week 6   0.0815 0.0917  0.0102  0.0038   0.0166   12.5093 0.0017
week 7   0.0819 0.0880  0.0061 -0.0003   0.0125    7.4668 0.0619
week 8   0.0843 0.0842 -0.0000 -0.0063   0.0063   -0.0289 0.9940