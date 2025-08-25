import pandas as pd
import numpy as np

exam_data = {
    'name':['Mahezleni','Tanvi','Sanjanaa','Laksh','Harshan','Jay','Aniksha','Laveena','Likith','Rubeshwaran'],
    'score':[20, 16.5, np.nan, 17.7, 19.2, np.nan, 8.3, 12.1, 15.7, 20],
    'attempts':[1, 2, 3, 1, 2, 3, 1, 2, 3, 1],
    'qualify':['yes', 'yes', 'yes', 'yes', 'yes', 'no', 'no', 'no', 'yes', 'yes']
}

label =  ['a','b','c','d','e','f','g','h','i','j']
df = pd.DataFrame(exam_data, index = label)

print(df.info())