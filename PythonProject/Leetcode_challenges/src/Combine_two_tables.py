import pandas as pd

data = {
    'personId':[1,2],
    'lastName': ['Wang', 'Alice'],
    'firstName': ['Allen', 'Bob']
}
person =pd.DataFrame(data)

address_data = {
    'addressId':[1,2],
    'personId':[2,3],
    'city': ['New York City', 'Leetcode'],
    'state': ['New York', 'California']
}

address=pd.DataFrame(address_data)
def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> None:
    output_df=pd.merge(person, address, how='left', on=['personId']).sort_values(['firstName'])
    return(output_df[['firstName','lastName','city','state']])

print(combine_two_tables(person, address))


