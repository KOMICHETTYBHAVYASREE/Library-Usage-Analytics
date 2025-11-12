import pandas as pd
from simple_colors import *

# To Supress Scientific Notation of Values
pd.set_option('display.float_format', lambda x: '%.2f' % x) # for 2 float points

# Looping Each Column and Writing Descriptive Stats

def Univariate(df):
    dcols = input("Enter Numeric Discrete Column Names Seperated by Commas: ").split(",")
    print()
    for col in df.columns:
        if df[col].dtype!=object and df[col].dtype!="datetime64[ns]":
            if col in dcols:
                print(green("#######################################################",['bold']))
                print(red("Column: ",['bold']), black(col,['bold']), red("(Numeric Discrete)",['bold']))
                print()
                print(cyan("            Uni-Variate Descriptive Stats              ",['bold']))
                print(green("#######################################################",['bold']))
                print()
                print(blue("Measures of Central Tendancy:",['bold','underlined']))
                print(magenta("Mean:",['bold']), round(df[col].mean()))
                print(magenta("Median:",['bold']), round(df[col].median()))
                print(magenta("Mode:",['bold']), df[col].mode()[0]) # Taking first value
                print()
                print(blue("Measures of Dispersion:",['bold','underlined']))
                print(magenta("Range:",['bold']), df[col].max()-df[col].min())
                print(magenta("Variance:",['bold']), round(df[col].var()))
                print(magenta("Standard Deviation:",['bold']), round(df[col].std()))
                print(magenta("Five Number Summary:",['bold']))
                print(round(df[col].describe())[['min','25%','50%','75%','max']])
                print()
                print(blue("Measures of Symmetry:",['bold','underlined']))
                print(magenta("Skewness:",['bold']), round(df[col].skew(),2))
                print(magenta("Kurtosis:",['bold']), round(df[col].kurt(),2))
                print()
            else:
                print(green("#######################################################",['bold']))
                print(green("Column: ",['bold']), black(col,['bold']), red("(Numeric Continuous)",['bold']))
                print()
                print(cyan("            Uni-Variate Descriptive Stats              ",['bold']))
                print(green("#######################################################",['bold']))
                print()
                print(blue("Measures of Central Tendancy:",['bold','underlined']))
                print(magenta("Mean:",['bold']), round(df[col].mean(),2))
                print(magenta("Median:",['bold']), df[col].median())
                print(magenta("Mode:",['bold']), df[col].mode()[0]) # Taking first value
                print()
                print(blue("Measures of Dispersion:",['bold','underlined']))
                print(magenta("Range:",['bold']), df[col].max()-df[col].min())
                print(magenta("Variance:",['bold']), round(df[col].var(),2))
                print(magenta("Standard Deviation:",['bold']), round(df[col].std(),2))
                print(magenta("Five Number Summary:",['bold']))
                print(round(df[col].describe(),2)[['min','25%','50%','75%','max']])
                print()
                print(blue("Measures of Symmetry:",['bold','underlined']))
                print(magenta("Skewness:",['bold']), round(df[col].skew(),2))
                print(magenta("Kurtosis:",['bold']), round(df[col].kurt(),2))
                print()
                
        elif df[col].dtype==object:
            print(green("#######################################################",['bold']))
            print(green("Column: ",['bold']), black(col,['bold']), red("(Categorical)",['bold']))
            print()
            print(cyan("            Uni-Variate Descriptive Stats              ",['bold']))
            print(green("#######################################################",['bold']))
            print()
            print(magenta("Number of Categories/Classes in column:",['bold']), df[col].nunique())
            print(magenta("Category Names:",['bold']))
            print(df[col].unique())
            print()
            print(magenta("Value Counts (FD) of each Category:",['bold']))
            print(df[col].value_counts())
            print()
            print(magenta("Value Counts of Each Class (FD) as Percentage:",['bold']))
            print(round((df[col].value_counts()/len(df))*100,2))
            print()
            print(blue("Measures of Central Tendancy:",['bold','underlined']))
            print(magenta("Mode:",['bold']), df[col].mode()[0])
            print()
            
        elif df[col].dtype=='datetime64[ns]':
            print(green("#######################################################",['bold']))
            print(green("Column: ",['bold']), black(col,['bold']), red("(DateTime)",['bold']))
            print()
            print(cyan("            Uni-Variate Descriptive Stats              ",['bold']))
            print(green("#######################################################",['bold']))
            print()
            print(blue("Measures of Dispersion:",['bold','underlined']))
            print(magenta("Start Date:",['bold']), df[col].min())
            print(magenta("End Date:",['bold']), df[col].max())
            print(magenta("Total Time Period (in Years):",['bold']), (df[col].max()-df[col].min()))
            print()
            print(magenta("Date Wise Count:",['bold']))
            print(df[col].value_counts())
            print()