# coding = utf-8
import configparser
from common.public import Public

class ReadConfig():

    def __init__(self):
        con_file = Public().projectPath()+'/config.ini'
        self.conf = configparser.ConfigParser()
        self.conf.read(con_file,'utf-8')

    def getOption(self,section,option=None):
        '''
        获取配置文件内容信息
        :param section: 要获取的section
        :param option: 要获取的option，不填就获取整个section的内容
        :return: 整个section内容或section+option对应的内容
        '''
        try:
            if option == None:
                return self.conf.items(section)
            else:
                return self.conf.get(section,option)
        except Exception as msg:
            return f'获取配置信息失败：{msg}'

if __name__ == '__main__':
    print(ReadConfig().getOption('driver'))
    print(ReadConfig().getOption('driver','url'))

