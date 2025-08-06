import pandas as pd
import tempfile
import csv

def read_csv(file_path):
    try:
        if file_path.filename.endswith('.csv'):
            df=pd.read_csv(file_path,encoding='utf-8',na_values=['NA','N/A','missing'])
        elif file_path.filename.endswith('.xlsx'):
            df=pd.read_excel(file_path,na_values=['NA','N/A','missing'])
        else:
            return None, None, None, 'Unsupported file format'
        
        for col in df.select_dtypes(include=['object']):
            df['col']=df['col'].astype(str).replace({r'"': '""'},regex=True)
            
        for col in df.columns:
            if 'date' in col.lower():
                df[col]=pd.to_datetime(df[col],errors='coerce')
                
            elif df[col].dtype=='object':
                try:
                    df['col']=pd.to_numeric(df[col])
                    
                except:
                    pass
        with tempfile.NamedTemporaryFile(delete=False,suffix='.csv',mode='w',newline='',encoding='utf-8') as temp_file:
            df.to_csv(temp_file.name,index=False,quoting=csv.QUOTE_ALL)
            return df, df.columns.tolist(), df.to_html(classes='table-auto q-full'), None
    except Exception as e:
        return None, None, None, str(e)
