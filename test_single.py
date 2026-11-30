import uhd

# Initialize the USRP device
usrp = uhd.usrp.MultiUSRP("")

# Get the RX subdevice specification for motherboard 0
rx_spec = usrp.get_rx_subdev_spec(0)

# Print the string representation
print(f"RX Subdev Spec: {rx_spec.to_string()}")
print("rx_spec", rx_spec)
print()
print("rf[0]", rx_spec[0])
print("rf[1]", rx_spec[1])
print("rf[2]", rx_spec[2])
print("rf[3]", rx_spec[3])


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