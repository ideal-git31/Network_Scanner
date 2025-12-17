import scapy.all as scapy

def create_packet(host):
    layer1 = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    layer2 = scapy.ARP(pdst=host)
    packet = layer1 / layer2
    return packet
     