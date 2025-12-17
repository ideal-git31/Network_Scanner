def get_alive(answered):
    alive_hosts = {}
    for sent, recieved in answered:
        alive_hosts[recieved.psrc] = recieved.hwsrc

    return alive_hosts    