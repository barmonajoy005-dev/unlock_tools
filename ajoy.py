
#!/bin/bash

# Control URLs
KEY_URL="https://pastebin.com/raw/dwKMkz0u"
STATUS_URL="https://pastebin.com/raw/kXBBM8mR"

# Color Display
clear
echo -e "\e[1;36m═════════════════════════════════════════"
echo -e "  \e[1;33mMENU BOOTLODER UNLOCK SERVER  "
echo -e "\e[1;36m═════════════════════════════════════════"


echo ""








# Key verification
echo -e "\e[1;33mEnter Key:\e[0m "
read -t 20 USER_KEY || { echo -e "\e[1;31m✗ Timeout\e[0m"; exit 1; }

STORED_KEY=$(curl -sL "$KEY_URL" || { echo -e "\e[1;31m✗ Connection error\e[0m"; exit 1; })
[ "$USER_KEY" != "$STORED_KEY" ] && echo -e "\e[1;31m✗ Invalid Key\e[0m" && exit 1

# Apply rules




# Apply rules
STATUS=$(curl -sL "$STATUS_URL")
case "$STATUS" in
    active)




while true
do

clear

echo -e "\e[1;36m═════════════════════════════════════════"
echo -e "  \e[1;33mMENU BOOTLODER UNLOCK SERVER  "
echo -e "\e[1;36m═════════════════════════════════════════"


echo ""

    
    

    echo "==============================="
    echo "  MOTOROLA UNLOCK TOOLS "
    echo "       AJOY BORMON        "
    echo "==============================="
    echo " "
    echo "1. Check Device Canection"
    echo "2. Check Fastboot Canection"
    echo "3. Get Unlock code"
    echo "4. Unlock bootloder "
    echo "0. Exit"    
    
    
    
    
    
    
    
    

    read -p "Choose option: " choice

    case $choice in
        1)
           termux-adb devices
            
            ;;
        2)
           termux-fastboot devices
            
            ;;
        3)
           termux-fastboot oem get_unlock_data
            ;;
        4)
           echo
    read -p "Enter Unlock Key: " key

    if [ -z "$key" ]; then
        echo "Unlock Key cannot be empty!"
    else
        termux-fastboot oem unlock "$key"
    fi
    ;;
            
            
            
            
        0)
            echo "Exiting..."
            break
            ;;
        *)
            echo "Invalid option!"
            ;;
    esac

    echo ""
done


        ;;
    *)
        echo -e "\e[1;31m✗ SERVER Offline\e[0m"
      
        echo -e "\e[1;32m✓  exit now\e[0m"
        ;;
esac
exit 0

