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

print("matches but index", channel[0], channel[1])
print("matches but the whole thing", channel)



# import loopback_testing as lt
# import argparse
# import sys

# sys.path.append('postprocessing')
# import processing as pr

# from ruamel.yaml import YAML as ym

# parser = argparse.ArgumentParser()
# parser.add_argument("yaml_file", nargs='?',
#     help='First file path') 
# args = parser.parse_args()

# yaml = ym()                         # Always use safe load if not dumping
# with open(args.yaml_file) as stream:
#    config = yaml.safe_load(stream)

# print("original is", config[])