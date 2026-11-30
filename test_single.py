import uhd

# Initialize the USRP device
usrp = uhd.usrp.MultiUSRP("")

# Get the RX subdevice specification for motherboard 0
rx_spec = usrp.get_rx_subdev_spec(0)

# Print the string representation
print(f"RX Subdev Spec: {rx_spec.to_string()}")
print("rx_spec", rx_spec)
print()
# print("type", type(rx_spec)) it is of type class uhd.libpyuhd.usurp.subdev_spec
print("subdev function", rx_spec.subdev_spec_t())
print("to_pp_string function", rx_spec.to_pp_string())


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