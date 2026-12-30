from ncclient import manager
import xml.dom.minidom

STATE = """
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces" />
</filter>
"""

LOOPBACK = """
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
 <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
  <interface>
   <Loopback>
    <name>2</name>
    <description>Created by interfaces.py</description>
    <ip>
     <address>
      <primary>
       <address>10.2.1.1</address>
       <mask>255.255.255.0</mask>
      </primary>
     </address>
    </ip>
   </Loopback>
  </interface>
 </native>
</config>
"""


def show_interfaces(m):
    reply = xml.dom.minidom.parseString(m.get(filter=STATE).xml)
    print("{:<18}{:<8}{:<20}{:>10}{:>10}".format("Interface", "Status", "MAC", "Received", "Sent"))
    for interface in reply.getElementsByTagName("interface"):
        values = [interface.getElementsByTagName(tag)[0].firstChild.data
                  for tag in ("name", "oper-status", "phys-address", "in-octets", "out-octets")]
        print("{:<18}{:<8}{:<20}{:>10}{:>10}".format(*values))


with manager.connect(host="192.168.56.101", port=830, username="cisco", password="cisco123!",
                     hostkey_verify=False) as m:
    m.timeout = 300
    show_interfaces(m)
    reply = m.edit_config(target="running", config=LOOPBACK)
    print("\nLoopback2:", "ok" if reply.ok else reply.error, end="\n\n")
    show_interfaces(m)
