# =====================================================================
#  TEACH THE AI YOUR IPs
#
#  1. Type the IP address of each device between the quotes " ".
#  2. Save the file (Ctrl+S).
#  3. In cmd run:   python my_ips.py
#
#  The AI reads your IPs and SecureCRT types the configs into your devices.
#  The IP phones on COREbaba Fa0/5 and Fa0/7 are set up with the CUCM automatically.
# =====================================================================

COREtaas = "10.21.1.2"      # core switch (VLAN 1)
COREbaba = "10.21.1.4"      # core switch (VLAN 1)

CAMERA_Fa0_6 = "10.21.50.6"  # IP camera on COREbaba port Fa0/6 (camera VLAN 50)
CAMERA_Fa0_8 = "10.21.50.8"  # IP camera on COREbaba port Fa0/8 (camera VLAN 50)

CUCM = "10.21.100.8"          # Call Manager (voice VLAN 100)


# ---------------- don't change anything below this line ----------------
if __name__ == "__main__":
    import builder
    builder.run_my_ips(COREtaas, COREbaba, CAMERA_Fa0_6, CAMERA_Fa0_8, CUCM)
