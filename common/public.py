import math
import os
import datetime


class Public():

    def projectPath(self):
        pro_path = os.path.dirname(os.path.dirname(__file__))
        return pro_path

    def nowDate(self):
        date = datetime.date.today()
        return date

    def timeFormat(self,duration):
        '''
        格式化时间间隔
        :param duration: 时间戳时间间隔差值
        :return: 格式化后的时间差
        '''
        days = math.floor(duration/3600/24)
        hours = math.floor(duration/3600%24)
        mins = math.floor(duration/60%60)
        secs = math.floor(duration%60)
        return f'{days}天{hours}时{mins}分{secs}秒'

    def getFileName(self,file):
        '''
        将文件路径和后缀分割处理，得到文件名称
        :param file: 带路径和后缀的文件
        :return: 文件名称
        '''
        file_name = os.path.split(file)[1].split('.')[0]
        return file_name


if __name__ == '__main__':
    print(Public().projectPath())
    print(Public().nowDate())
    print(os.path.abspath(__file__))
    print(os.path.split(os.path.abspath(__file__))[1].strip('.py'))
    print(Public().getFileName(os.path.abspath(__file__)))