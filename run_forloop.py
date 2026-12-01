import argparse
import time
import uhd
import re

from ruamel.yaml import YAML as ym

# parsing the given info into the file, end frequency, and the size of the steps
parser = argparse.ArgumentParser()
parser.add_argument("yaml_file", nargs='?',
    help='First file path') 
parser.add_argument("end_freq", nargs='?',
    help='Last frequency you want run')
parser.add_argument("step", nargs='?',
    help="space between each frequency")
args = parser.parse_args()
yaml_file = args.yaml_file
end_freq = int(args.end_freq)
step = int(args.step)

# Figure out if using channel 0 or channel 1
usrp = uhd.usrp.MultiUSRP("")
rx_spec = usrp.get_rx_subdev_spec(0)
string_spec = str(rx_spec) # String version of the specs to use regex on to get the channel
channel = re.findall(r"\bChannel\s+(\d+)", string_spec) 
if channel == 0:
    is_RF0 = True #Using RF0
if channel == 1:
    is_RF0 = False #Using RF1
else:
    is_RF0 = True #If whatever reason channel doesn't give a value, just default to using RF0 config

yaml = ym()                         # Always use safe load if not dumping
with open(args.yaml_file) as stream:
   config = yaml.load(stream)

if is_RF0:
    for i in range(int(config['RF0']['freq']), end_freq, step):
        
        config['RF0']['freq'] = i
        with open(args.yaml_file, "w") as stream:
            config = yaml.dump(config, stream)
        with open(yaml_file) as stream:
            config = yaml.load(stream)
        print("new freq", config['RF0']['freq'])
# print("matches but index", channel[0])
# print("matches but the whole thing", channel)

# #open it the first time to get the first frequency
# yaml = ym()                         
# with open(yaml_file) as stream:
#    config = yaml.load(stream)

# start_freq = 
# for i in range()



# print("filename", args.yaml_file)