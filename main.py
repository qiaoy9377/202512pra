import os
import time
import unittest
import subprocess
import threading
from common.public import Public
from common.MergeReport import MergeReport

def maxThreads():
    pool_sema = threading.BoundedSemaphore(value=3)
    return pool_sema

def run(file):
    with maxThreads():
        subprocess.run(f'python {file}')

def excute():
    case_path = Public().projectPath()+'/testCase/'
    case_list = os.listdir(case_path)
    t_list = []
    for case in case_list:
        case_name = Public().getFileName(case)
        t = threading.Thread(target=run,name=case_name,args=(case_path+case,))
        t.setDaemon(True)
        t_list.append(t)
    for t in t_list:
        t.start()

    for t in t_list:
        t.join()

if __name__ == '__main__':
    start_time = time.time()
    excute()
    end_time = time.time()
    duration = end_time-start_time
    elapse = Public().timeFormat(duration)
    start = time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(start_time))
    MergeReport().merge(start,elapse)
