import xlrd
xlrd.xlsx.ensure_elementtree_imported(False, None)
xlrd.xlsx.Element_has_iter = True

def read_excel(path, sheetname):
    workbook = xlrd.open_workbook(path)
    worksheet = workbook.sheet_by_name(sheetname)
    rows = worksheet.get_rows()
    header = next(rows)

    d = {}
    for row in rows:
        if type(row[1].value) == float:
            d[row[0].value] = str(int(row[1].value))
        else:
            d[row[0].value] = row[1].value

    return d
