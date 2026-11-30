import pandas as pd

from scipy.stats import ttest_1samp


data = pd.read_csv("C:/Users/LAB1/Desktop/InternetMobileTime.csv")


x = data.iloc[:, 0]


t, p = ttest_1samp(x, 144)


print("Sample Mean =", x.mean())
print("t-value =", t)
print("p-value =", p)


if p < 0.05:
    print("Reject H0")
    print("There is evidence that the population mean is different from 144 minutes.")
else:
    print("Fail to Reject H0")
    print("There is no evidence that the population mean is different from 144 minutes.")
