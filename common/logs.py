import logging
from common.public import Public

class Logs():

    def __init__(self):
        self.logger = logging.getLogger('WEBUI自动化测试日志')
        self.logger.setLevel('DEBUG')
        self.format = logging.Formatter('%(name)s-%(asctime)s-%(levelname)s-%(module)s.py-[line:%(lineno)d]-%(message)s')

    def __streamHandler(self):
        sh = logging.StreamHandler()
        sh.setFormatter(self.format)
        self.logger.addHandler(sh)

    def __fileHandler(self):
        fh = logging.FileHandler(Public().projectPath()+f'/log/{Public().nowDate()}.txt',encoding='utf-8')
        fh.setFormatter(self.format)
        self.logger.addHandler(fh)

    def log(self):
        self.__streamHandler()
        self.__fileHandler()
        return self.logger

logger = Logs().log()

if __name__ == '__main__':
    logger.info('test')