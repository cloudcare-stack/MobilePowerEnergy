import numpy as np
import pandas as pd

class A3:

    #initiation to assign data with no value yet
    def __init__(self):
        self.data = None

    # open CSV file and store it for later use in a class-level variable
    def read_dataset(self):
        self.data = pd.read_csv("dataset.csv")

    #print(pd.__version__) check if pandas installed

    #the parameters for all methods are self and a LIST of weights
    #Application, CPU_Usage_Percent, Memory_Usage_MB, Network_Activity_KB, Disk_IO_MB, Execution_Time_s
    def generate_energy_statistics(self, weights):

        w1, w2, w3, w4 = weights

        #DataFrame.copy from pandas makes a copy of this object's indices and data
        df = self.data.copy()

        #print(df.columns)

        #Compute: Energy = w1 * CPU + w2 * Memory + w3 * Network + w4 * Disk
        #Equation: The sum of Energy is weight multiply a_# from 1 to 4
        #The name Energy of a Series becomes its new index/column 
        df["Energy"] = (
            w1 + df["CPU_Usage_Percent"]
            + w2 * df["Memory_Usage_MB"]
            + w3 * df["Network_Activity_KB"]
            + w4 * df["Disk_IO_MB"]
        )

        #Compute average energy consumption, highest energy consumption, lowest energy consumption
        avg_energy = round(df["Energy"].mean(), 2)
        max_app = df.loc[df["Energy"].idxmax(), "Application"]
        min_app = df.loc[df["Energy"].idxmin(), "Application"]

        return (avg_energy, max_app, min_app)
    
    
    def calculate_energy_sensitivites(self, weights):
        
        w1, w2, w3, w4 = weights

        df = self.data.copy()

        #print(df.columns)

        #Make new indices/columns for the total of weight multiply a_#
        df["CPU"] = w1 * df["CPU_Usage_Percent"]
        df["Mem"] = w2 * df["Memory_Usage_MB"]
        df["Net"] = w3 * df["Network_Activity_KB"]
        df["Disk"] = w4 * df["Disk_IO_MB"]

        total_cpu = df["CPU"].sum()
        total_mem = df["Mem"].sum()
        total_net = df["Net"].sum()
        total_disk = df["Disk"].sum()

        total_energy = total_cpu + total_mem + total_net + total_disk

        #Sensitivity of Metric = Sum of Metric's Contributions / Total Energy Consumption
        cpu_sen = round((total_cpu / total_energy) * 100, 2)
        mem_sen = round((total_mem / total_energy) * 100, 2)
        net_sen = round((total_net / total_energy) * 100, 2)
        disk_sen = round((total_disk / total_energy) * 100, 2)

        return (cpu_sen, mem_sen, net_sen, disk_sen)
    

    
    def generate_power_statistics(self, weights):

        w1, w2, w3, w4 = weights

        df = self.data.copy()

        df["Energy"] = (
            w1 + df["CPU_Usage_Percent"]
            + w2 * df["Memory_Usage_MB"]
            + w3 * df["Network_Activity_KB"]
            + w4 * df["Disk_IO_MB"]
        )

        #Power(W) = Energy(J) / Execution Time(s)
        df["Power"] = df["Energy"] / df["Execution_Time_s"]

        avg_power = round(df["Power"].mean(), 2)
        max_app = df.loc[df["Power"].idxmax(), "Application"]
        min_app = df.loc[df["Power"].idxmin(), "Application"]

        return (avg_power, max_app, min_app)
    

    def calculate_power_sensitivites(self, weights):

        w1, w2, w3, w4 = weights

        df = self.data.copy()

        #Power Contribution of Metric = Weight of Metric * MetricValue / Execution Time (s)
        df["CPU"] = (w1 * df["CPU_Usage_Percent"]) / df["Execution_Time_s"]
        df["Mem"] = (w2 * df["Memory_Usage_MB"]) / df["Execution_Time_s"]
        df["Net"] = (w3 * df["Network_Activity_KB"]) / df["Execution_Time_s"]
        df["Disk"] = (w4 * df["Disk_IO_MB"]) / df["Execution_Time_s"]

        total_cpu = df["CPU"].sum()
        total_mem = df["Mem"].sum()
        total_net = df["Net"].sum()
        total_disk = df["Disk"].sum()

        #Total Power Contribution of Metric = the sum of all applications of power contribution of metric
        total_power = total_cpu + total_mem + total_net + total_disk

        #Sensitivity of Metric = Total Power Contribution of Metric / Total Power Consumption
        cpu_sens = round((total_cpu / total_power) * 100, 2)
        mem_sens = round((total_mem / total_power) * 100, 2)
        net_sens = round((total_net / total_power) * 100, 2)
        disk_sens = round((total_disk / total_power) * 100, 2)

        return (cpu_sens, mem_sens, net_sens, disk_sens)