import openpyxl
import xlrd
from common.public import Public

class ReadExcel():

    def __init__(self,fileName):
        file = Public().projectPath()+f'/testData/{fileName}'
        self.f = xlrd.open_workbook(file)
        self.sheet = self.f.sheet_by_index(0)
        self.rows = self.sheet.nrows

    def readExcel(self,className,methodName):
        '''
        读取excel文件中的测试数据
        :param className: 类名
        :param methodName: 方法名
        :return: 测试数据
        '''
        for i in range(1,self.rows):
            try:
                if self.sheet.cell(i,0).value == className and self.sheet.cell(i,1).value == methodName:
                    return self.sheet.cell(i,2).value
            except Exception as msg:
                return f'未查询到测试数据，错误信息：{msg}'


if __name__ == '__main__':
    # re = ReadExcel('testdata.xls')
    data = ReadExcel('testdata.xls').readExcel('BaiduTest','searchE')
    print(f'测试数据为：{data}')

