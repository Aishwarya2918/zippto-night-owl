# Unit economics since launch (Rs per order)

## By period

       orders     gmv  discount  delivery_fee  net_rev  rider_cost  packaging  var_cm  refund  store     cm
night                                                                                                      
False  144383  575.30     11.73         15.00   138.99       34.81        7.0   97.17   10.42   0.00  97.17
True    29343  475.08     10.84         11.58   113.71       58.00        7.0   48.71   12.92  70.23 -21.52

## By hour band

       orders     gmv  discount  delivery_fee  net_rev  rider_cost  packaging  var_cm  refund  store     cm
band                                                                                                       
00-04   29343  475.08     10.84         11.58   113.71        58.0        7.0   48.71   12.92  70.23 -21.52
06-12   30545  573.51     11.63         15.00   138.61        34.0        7.0   97.61   10.76   0.00  97.61
12-17   39435  579.37     11.73         15.00   139.88        34.0        7.0   98.88   10.46   0.00  98.88
17-22   59747  573.48     11.77         15.00   138.58        34.0        7.0   97.58   10.16   0.00  97.58
22-24   14656  575.48     11.74         15.00   139.02        42.0        7.0   90.02   10.63   0.00  90.02

## By city and period

                 orders     gmv  discount  delivery_fee  net_rev  rider_cost  packaging  var_cm  refund   store     cm
city      night                                                                                                       
Bengaluru False   48679  574.42     11.70         15.00   138.80       34.81        7.0   96.98   10.50    0.00  96.98
          True    10070  477.32     10.74         11.75   114.39       58.00        7.0   49.39   13.29   51.16  -1.77
Gurugram  False   25770  577.50     11.88         15.00   139.44       34.81        7.0   97.63   10.35    0.00  97.63
          True     5239  471.39     10.92         11.38   112.68       58.00        7.0   47.68   12.88   98.34 -50.65
Hyderabad False   25581  575.15     11.80         15.00   138.94       34.80        7.0   97.14   10.12    0.00  97.14
          True     5061  478.21     11.08         11.89   114.65       58.00        7.0   49.65   11.50  101.80 -52.14
Mumbai    False   44353  575.08     11.62         15.00   138.96       34.82        7.0   97.14   10.52    0.00  97.14
          True     8973  472.94     10.77         11.33   113.01       58.00        7.0   48.01   13.32   57.42  -9.41

## Night by experiment group

                     orders     gmv  discount  delivery_fee  net_rev  rider_cost  packaging  var_cm  refund  store     cm
night grp                                                                                                                
False control         71512  574.03     11.69          15.0   138.72       34.81        7.0   96.90   10.44   0.00  96.90
      free_delivery   72871  576.54     11.76          15.0   139.25       34.81        7.0   97.44   10.39   0.00  97.44
True  control         13589  474.54     10.97          25.0   126.99       58.00        7.0   61.99   12.98  70.28  -8.29
      free_delivery   15754  475.54     10.73           0.0   102.26       58.00        7.0   37.26   12.86  70.19 -32.93

## Night totals
Store cost Rs 2,060,800; night contribution Rs -631,513; after also deducting 22% of refunds Rs -714,893 (-24.36/order)

Break-even extra contribution needed per night order: Rs 21.52

## CM per order by week since launch

night  False  True 
ist                
1      97.61 -23.39
2      97.11 -21.06
3      96.82 -21.80
4      97.22 -21.87
5      96.86 -21.17
6      96.60 -20.93
7      97.97 -22.09
8      97.21 -19.67