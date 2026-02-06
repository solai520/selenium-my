import xlrd
path = r'C:\Users\HP\PycharmProjects\selenium project\data\testdata.xls'
# ## open the excel
def reg_store_read():
    workbook= xlrd.open_workbook(path)
    #print(workbook)             ## Book object
# ## open the worksheet
    worksheet = workbook.sheet_by_name('Sheet1')
    #print(worksheet)            ## Sheet object
    rows = worksheet.get_rows()               ## generator object
    header=next(rows)
    res={}
    for ele in rows:
      res[ele[0].value] = ele[1].value
    return res
data=reg_store_read()
print(data)r
'''workbook = xlrd.open_workbook(path)
print(workbook.sheet_names())'?/ zx