import numpy as np              
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit  
from fitting_functions import * 

data = np.loadtxt("tips.csv", delimiter=",", dtype=str)
bill = data[1:, 0].astype(np.float32)   
tip  = data[1:, 1].astype(np.float32)   
pct  = data[1:, 6].astype(np.float32)   

params, params_cov = curve_fit(linear, bill, tip)
slope_tip, intercept_tip = params

#Parameters for Tip vs Bill
print("slope =", slope_tip)
print("intercept =", intercept_tip)
print_equation(slope_tip, intercept_tip, "dollars", "dollars")
#The equation of the line (Tip vs Bill):y=0.18221473222560391(dollar/dollar) x +-0.2922674195507699dollars

plt.figure()
plt.scatter(bill, tip, label="Data")
x_line = np.linspace(bill.min(), bill.max(), 200)
y_line = linear(x_line, slope_tip, intercept_tip)
plt.plot(x_line, y_line, label="Linear Fit")
plt.xlabel("Bill (dollars)")
plt.ylabel("Tip (dollars)")
plt.title("Tip vs Bill")
plt.show()



#Percent Tip (y) vs Bill (x)

params_pct, cov_pct = curve_fit(linear, bill, pct)
slope_pct, intercept_pct = params_pct
#parameters for PctTip vs Bill
print("slope =", slope_pct)
print("intercept =", intercept_pct)
print_equation(slope_pct, intercept_pct, "dollars", "percent")
#The equation of the line is:y=0.04881243455874584(percent/dollar) x +15.509648238069316percent

plt.figure()
plt.scatter(bill, pct, label="Data")
x_line2 = np.linspace(bill.min(), bill.max(), 200)
y_line2 = linear(x_line2, slope_pct, intercept_pct)
plt.plot(x_line2, y_line2, label="Linear Fit")
plt.xlabel("Bill (dollars)")
plt.ylabel("Percent Tip (%)")
plt.title("Percent Tip vs Bill")
plt.show()
