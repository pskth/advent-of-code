#!/bin/bash

echo "what is the year?"
read year

if [ -e "$year" ]; then
    echo "Year ${year} folder already exisis"
    exit 
fi

mkdir "$year"
cd "$year"
d=1
while [[ $d -lt 13 ]]
do
    if [[ $d -lt 10 ]]
    then
        day="d0$d"
    else
        day="d$d"
    fi
    
    mkdir "$day"
    cd "$day"
    touch sample.txt
    touch input.txt
    touch "${day}_q1.py"
    touch "${day}_q2.py"

    d=$(($d+1))

    cd ../
done

echo "Template Folder Created."




