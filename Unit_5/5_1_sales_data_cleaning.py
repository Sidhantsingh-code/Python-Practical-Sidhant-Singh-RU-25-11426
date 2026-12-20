import pandas as pd

def main():
    rows=[
    [1001,"2026-11-01","North","Electronics","Mouse",4,500],
    [1002,"2026-11-02","South","Stationery","Notebook",10,60],
    [1003,"2026-11-03","East","Electronics","Keyboard",3,900],
    [1004,"2026-11-04","West","Home","Bottle",5,250],
    [1005,"2026-11-05","North","Stationery","Pen",20,15],
    [1006,"2026-11-06","South","Electronics","Headphones",2,1500],
    [1007,"2026-11-07","East","Home","Lamp",3,700],
    [1008,"2026-11-08","West","Stationery","Folder",8,40],
    [1009,"2026-11-09","North","Electronics","USB Drive",6,400],
    [1010,"2026-11-10","South","Home","Mug",7,120],
    [1011,"2026-11-11","East","Stationery","Marker",9,35],
    [1012,"2026-11-12","West","Electronics","Webcam",2,1800],
    [1013,"2026-11-13","North","Home","Clock",4,350],
    [1014,"2026-11-14","South","Stationery","Eraser",15,10],
    [1015,"2026-11-15","East","Electronics","Speaker",3,1200],
    [1015,"2026-11-15","East","Electronics","Speaker",3,1200],
    [1016,"2026-11-16","West","Home","Cushion",None,450]]
    cols=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
    df=pd.DataFrame(rows,columns=cols)
    df.loc[2,"Units_Sold"]=None; df.loc[6,"Unit_Price"]=None
    df.to_csv("sales_raw.csv",index=False)
    print("RAW DATA\n",df.to_string(index=False))
    df=df.drop_duplicates().copy()
    df["Units_Sold"]=df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"]=df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Date"]=pd.to_datetime(df["Date"])
    df["Total_Sales"]=df["Units_Sold"]*df["Unit_Price"]
    df["Aligned_Total"]=df["Units_Sold"].mul(df["Unit_Price"],fill_value=0)
    print("\nNorth region using loc:\n",df.loc[df.Region=="North"].to_string(index=False))
    print("\nFirst five rows using iloc:\n",df.iloc[:5].to_string(index=False))
    print("\nRegion summary:\n",df.groupby("Region").Total_Sales.agg(["sum","mean","count"]))
    print("\nCategory summary:\n",df.groupby("Category").Total_Sales.agg(["sum","mean","count"]))
    print("\nDescribe:\n",df.describe(include="all").to_string())
    df.to_csv("sales_cleaned.csv",index=False)
    print("\nSaved sales_raw.csv and sales_cleaned.csv")

if __name__ == "__main__": main()
