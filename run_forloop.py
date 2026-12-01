import argparse
import time
import uhd
import re
from run import RadarProcessRunner
import signal

from ruamel.yaml import YAML as ym

def sigint_handler(signum, frame):
    runner.stop() # On Ctrl-C, attempt to stop radar process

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

if(yaml_file == None):
    print("Missing the first config file")
    exit(1)
if(end_freq == None):
    print("Missing ending frequency")
    exit(1)
if(step == None):
    print("Missing step for frequencies")
    exit(1)

# # Figure out if using channel 0 or channel 1
# usrp = uhd.usrp.MultiUSRP("")
# rx_spec = usrp.get_rx_subdev_spec(0)
# string_spec = str(rx_spec) # String version of the specs to use regex on to get the channel
# channel = re.findall(r"\bChannel\s+(\d+)", string_spec) 
# if channel == 0:
#     frontend = 'RF0' #Using RF0
# if channel == 1:
#     frontend = 'RF1' #Using RF1
# else:
#     frontend = 'RF0' #If whatever reason channel doesn't give a value, just default to using RF0 config

frontend = 'RF0'
yaml = ym()                         # Always use safe load if not dumping
with open(args.yaml_file) as stream:
   config = yaml.load(stream)

for i in range(int(config[frontend]['freq']), end_freq, step):
    # The first time it runs, the edited frequency will still be the starting frequency
    config[frontend]['freq'] = i
    with open(args.yaml_file, "w") as stream:
        config = yaml.dump(config, stream)
    with open(yaml_file) as stream:
        config = yaml.load(stream)
    
    runner = RadarProcessRunner(yaml_file)
    print("Setup for frequency", config[frontend]['freq'], "Using frontend", frontend)
    runner.setup()
    runner.run()
    signal.signal(signal.SIGINT, sigint_handler)
    runner.wait()
    runner.stop()