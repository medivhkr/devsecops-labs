#!/bin/bash
targets="192.168.101.1 192.168.102.1 10.0.1.1 192.168.101.2 192.168.102.2
         10.0.1.2 10.0.1.3 10.0.1.4 10.0.1.5
         10.0.1.129 10.0.1.130 10.0.2.129 10.0.2.130 192.168.102.3 192.168.101.100"

for device in R1 R2 R3 SWL1 SWL2 SWR1 SWR2 SWR3 SWR4 Admin PC1 PC2 PC3 PC4 Example-Server; do
    answers=$(for target in $targets; do
        ip netns exec $device ping -q -c 1 -W 2 $target > /dev/null && echo ok &
    done; wait)
    echo "$device: $(echo "$answers" | grep -c ok) of $(echo $targets | wc -w)"
done
