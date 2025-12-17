import scapy.all as scapy

def send_packet(packet):
    answered, unanswered = scapy.srp(
        packet, timeout=1, verbose=False
    )
    if answered:
        return answered
    else:
        return None