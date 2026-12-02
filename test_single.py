start = 30
stop = 40
step = 20
for i in range(start, stop, step):
    print(i)


'''
import argparse
import time

from ruamel.yaml import YAML as ym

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

#open it the first time to get the first frequency
yaml = ym()                         
with open(yaml_file) as stream:
   config = yaml.load(stream)

start_freq = int(config["RF0"]['freq'])
for i in range(start_freq, end_freq, step):
   print("current freq", config["RF0"]['freq'])
   config['RF0']['freq'] = i
   with open(args.yaml_file, "w") as stream:
      config = yaml.dump(config, stream)
   with open(yaml_file) as stream:
      config = yaml.load(stream)
   print("new freq", config['RF0']['freq'])



print("filename", args.yaml_file)
'''


'''
print("original is", config['RF0']["freq"])
config['RF0']["freq"] = 300e6

#write it
with open(args.yaml_file, "w") as stream:
   config = yaml.dump(config, stream)

#read it after it is written
with open(args.yaml_file) as stream:
   config = yaml.load(stream)
print("now is", config['RF0']["freq"])

time.sleep(3)

config['RF0']["freq"] = 200e6
#write it
with open(args.yaml_file, "w") as stream:
   config = yaml.dump(config, stream)

#read it after it is written
with open(args.yaml_file) as stream:
   config = yaml.load(stream)
print("now is", config['RF0']["freq"])
'''

# this is to test if we can somehow determine what channel we are using, the result
# is we get 0 in channel[0] so we can use that to make a true false for the RF0 or RF1
# stuff for writing the frequency in the file name and for editing the frequency
'''
import uhd
import re

# Initialize the USRP device
usrp = uhd.usrp.MultiUSRP("")

# Get the RX subdevice specification for motherboard 0
rx_spec = usrp.get_rx_subdev_spec(0)

# Print the string representation
print(f"RX Subdev Spec: {rx_spec.to_string()}")
print(rx_spec)

string_spec = str(rx_spec)
print("string version")
print(string_spec)
channel = re.findall(r"\bChannel\s+(\d+)", string_spec) 

print("matches but index", channel[0])
print("matches but the whole thing", channel)
'''

