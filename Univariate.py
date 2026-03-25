import pandas as pd
import numpy as np

class UnivariateClass():
    import pandas as pd
    import numpy as np
    
    @staticmethod
    def QualQuan(dataset):
        Quan,Qual=[],[]
        for columnName in dataset.columns:
            if dataset[columnName].dtypes=='O':
                Qual.append(columnName)
            else:
                Quan.append(columnName)
        return(Qual,Quan)
        
    
    @staticmethod
    def Univariate_Table(dataset,quan):
        dataset = dataset.copy()
        descriptive=pd.DataFrame(index=["Mean","Median","Mode","Q1:25%","Q2:50%","Q3:75%","99%","Q4:100%","IQR","1.5rule","Lesser","Greater","Min","Max"],columns=quan)
        descriptive = dataset[quan].describe()

        
        for columnName in quan:
            descriptive[columnName]["Mean"]=dataset[columnName].mean()
            descriptive[columnName]["Median"]=dataset[columnName].median()
            descriptive[columnName]["Mode"]=dataset[columnName].mode()[0]
            descriptive[columnName]["Q1:25%"]=dataset.describe()[columnName]["25%"]
            descriptive[columnName]["Q2:50%"]=dataset.describe()[columnName]["50%"]
            descriptive[columnName]["Q3:75%"]=dataset.describe()[columnName]["75%"]
            descriptive[columnName]["99%"]=np.percentile(dataset[columnName],99)
            descriptive[columnName]["Q4:100%"]=dataset.describe()[columnName]["max"]
            #IQR = Q3-Q1
            descriptive[columnName]["IQR"]=(descriptive[columnName]["Q3:75%"])-(descriptive[columnName]["Q1:25%"])
            #1.5 rule = 1.5 * IQR
            descriptive[columnName]["1.5rule"]=(1.5)*descriptive[columnName]["IQR"]
            #Lesser = Q1 - 1.5 rule
            descriptive[columnName]["Lesser"]=(descriptive[columnName]["Q1:25%"])-(descriptive[columnName]["1.5rule"])
            #Greater = Q3 + 1.5 rule
            descriptive[columnName]["Greater"]=(descriptive[columnName]["Q3:75%"])+(descriptive[columnName]["1.5rule"])
            #Min = dataset[columnName].min ()
            descriptive[columnName]["Min"]=dataset[columnName].min()
            #Max = dataset[columnName].max ()
            descriptive[columnName]["Max"]=dataset[columnName].max()

        return descriptive
    
    @staticmethod
    def check_OutlierColumns(descriptive,quan):
        lesser=[]
        greater=[]
        for columnName in quan:
            if(descriptive[columnName]["Min"]<descriptive[columnName]["Lesser"]):
                lesser.append(columnName)
            if(descriptive[columnName]["Max"]>descriptive[columnName]["Greater"]):
                greater.append(columnName)
                    
        return lesser,greater
        
    @staticmethod
    def replace_Outlier(dataset,descriptive,lesser,greater):
        for columnName in lesser:
            dataset[columnName][dataset[columnName]<descriptive[columnName]["Lesser"]]=descriptive[columnName]["Lesser"]
        for columnName in greater:
            dataset[columnName][dataset[columnName]>descriptive[columnName]["Greater"]]=descriptive[columnName]["Greater"]
