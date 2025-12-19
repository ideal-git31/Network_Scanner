# NETWORK SCANNER TOOL

A Network Scanner Tool using python's scapy library.

## Project Overview

It is tool to scan around the network for alive hosts and prints all the alive host present in that network in tabular format into the terminal.

    * Creates it's own ARP protocol packets and sends it accross the network
    * Scans the whole network and get all the alive hosts
    * Prints all the alive hosts using mac_vndor_lookup and preetytable libraries

This is easy to use tool to find alive hosts in the network and can be used by students or developers. 

## Usage

1. Clone whole project into your system.
2. Install all dependencies

       pip3 install -r requirements.txt
   OR

       pip3 install scapy
       pip3 install mac_vendor_lookup
       pip3 install prettytable

3. Run

       python3 main.py 198.1.2.0/24
   

## Project Structure

    Network_Scanner/
    |
    |--- src/
    |     |--- Create_Packet.py   # Create an ARP protocol packet
    |     |--- Send_Packet.py     # Sends the packet throughout the network
    |     |--- Get_Alive.py       # Get the alive hosts present throughout the network
    |     |--- Print_Alive.py     # Prints the list of all the alive hosts
    |     |--- net_scan.py        # Controller program for scanning
    |
    |--- main.py                  # Provides Command-Line interface using argparse
    |--- requirements.txt
    |--- README.md
