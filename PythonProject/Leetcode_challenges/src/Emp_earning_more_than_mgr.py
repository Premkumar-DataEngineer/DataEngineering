import pandas as pd
import numpy as np
data = {
    'id':[1,2,3,4],
    'name': ['Joe', 'Henry', 'Sam', 'Max'],
    'salary':[70000,80000,60000,90000],
    'managerId': [3, 4, np.nan, np.nan]  # You can also use None instead of np.nan
}

employee = pd.DataFrame(data)
print(employee.to_string(index=False))

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    output_df=pd.merge(employee, employee, left_on='managerId', right_on='id', how='inner', suffixes=('_emp','_mgr'))
    print(output_df[['id_mgr','name_mgr','salary_mgr']])
    output_df=(output_df[output_df['salary_mgr'] < output_df['salary_emp']][['name_emp']]
               .rename(columns={'name_emp':'Employee'})
               )
    return(output_df.to_string(index=False))
find_employees(employee)