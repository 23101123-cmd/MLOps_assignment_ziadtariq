import pandas as pd
from sklearn.model_selection import train_test_split
from src.common import FEATURES,TARGET,features
if __name__=='__main__':
    df=pd.read_csv('data/raw.csv'); x=features(df); y=df[TARGET]
    assert set(y.unique())=={0,1}
    clean=x.assign(**{TARGET:y})
    train,test=train_test_split(clean,test_size=.2,random_state=42,stratify=y)
    train.to_csv('data/train.csv',index=False); test.to_csv('data/test.csv',index=False)
    print('Rows:',len(train),len(test))
