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
end_freq = args.end_freq
step = args.step

if(yaml_file == None):
    print("ERROR: Missing the first config file")
    exit(1)
if(end_freq == None):
    print("ERROR: Missing ending frequency")
    exit(1)
if(step == None):
    print("ERROR: Missing step for frequencies")
    exit(1)
if(int(step) == 0):
    print("ERROR: Step frequency can't be zero")
    exit(1)

# Need to read what the first frequency is for other error checking so need to load the file
frontend = 'RF0' # Assuming using RF0 frontend configuration
yaml = ym()                         # Always use safe load if not dumping
with open(args.yaml_file) as stream:
   config = yaml.load(stream)

if(int(config[frontend]['freq']) == int(end_freq)):
    print("ERROR: Starting and stopping frequencies are equal. The range function will not work. Did you mean to just use run.py?")
    exit(1)
if(int(config[frontend]['freq']) > int(end_freq)):
    print("ERROR: Stop frequency is less than start frequency. The range function will not work.")
    exit(1)

for i in range(int(config[frontend]['freq']), int(end_freq), int(step)):
    # The first time it runs, the edited frequency will still be the starting frequency
    config[frontend]['freq'] = i
    with open(args.yaml_file, "w") as stream:
        config = yaml.dump(config, stream)
    with open(yaml_file) as stream:
        config = yaml.load(stream)

    print("GOING TO START THE SETUP")
    runner = RadarProcessRunner(yaml_file)
    print("Setup for frequency", config[frontend]['freq'], "Using frontend", frontend)
    runner.setup()
    print("THE SETUP IS COMPLETEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
    runner.run()
    print("THE RUNNER IS COMPLETEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
    signal.signal(signal.SIGINT, sigint_handler)
    runner.wait()
    print("THE WAIT IS COMPLETEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
    runner.stop()
    print("THE STOP IS COMPLETEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")