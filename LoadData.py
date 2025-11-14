import pandas as pd

root = "C:/Users/janno/OneDrive/Documenten/Werk Rasmus/FEM21010 Python/"
RET = pd.read_csv(root+"Data/10_Industry_Portfolios.csv")
RET = RET[(RET["yyyymm"] >= 196501) & (RET["yyyymm"] <= 202501)]
RET.loc[:, RET.columns != "yyyymm"] = RET.loc[:, RET.columns != "yyyymm"] / 100

FF5 = pd.read_csv(root + "Data/F-F_Research_Data_5_Factors_2x3.csv")
FF5 = FF5[(FF5["yyyymm"] >= 196501) & (FF5["yyyymm"] <= 202501)]
FF5.loc[:, FF5.columns != "yyyymm"] = FF5.loc[:, FF5.columns != "yyyymm"] / 100

