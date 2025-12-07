import os,HTMLTestRunner
from common.public import Public
from PO.baiduPage import BaiduPage
from common.readExcel import ReadExcel
from common.myTest import MyTest
from common.logs import logger
import inspect,time,unittest

class BaiduTest(MyTest):

    bp = BaiduPage()

    def testsearchE(self):
        className = self.__class__.__name__
        methodName = inspect.currentframe().f_code.co_name
        logger.debug(f'类名为：{className}，方法名为{methodName}')
        try:
            testData = ReadExcel('testdata.xls').readExcel(className,methodName)
            logger.debug(f'测试数据为{testData}')
            self.bp.searchInput(testData)
            self.bp.buttonClick()
            time.sleep(2)
            assert 'python' in self.bp.getPage(),print('断言失败')
        except Exception as msg:
            logger.error(f'用例执行出错：{msg}')

    def testsearchC(self):
        classname = self.__class__.__name__
        methodname = inspect.currentframe().f_code.co_name
        try:
            testData = ReadExcel('testdata.xls').readExcel(classname,methodname)
            self.bp.searchInput(testData)
            self.bp.buttonClick()
            time.sleep(2)
            assert '自动化测试' in self.bp.getPage(),print('断言失败')
        except Exception as msg:
            logger.error(f'用例执行失败：{msg}')


if __name__ == '__main__':
    report_name = Public().getFileName(os.path.abspath(__file__))
    logger.debug(f'报告名称：{report_name}')
    report = Public().projectPath()+f'/report/{report_name}.html'
    logger.debug(f'报告路径+文件：{report}')
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(BaiduTest)
    with open(report,'wb') as r:
        runner = HTMLTestRunner.HTMLTestReportCN(stream=r,title='WEB自动化测试报告',description='WEB自动化测试结果如下：')
        runner.run(suite)

