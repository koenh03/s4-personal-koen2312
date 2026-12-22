# -*- coding: utf-8 -*-
number= input ('What is your student number? ')
print ('\n-------Your Assignment: --------')
tens=int(int(number)/10)%3
dimens=('- Make the robot 3 x as long, make sure the wheels are still at the front and at the back of your robot.','- Make the robot two time as high, make also the wheels bigger.','- Make the robot three times as wide, also move the wheels so they are still at the side of the robot.')
print (dimens[tens])
ones=int(number)%4
sensors=['air speed sensor :  read out differential pressure & temperature value (no direct air speed given)','air pressure sensor','altimeter sensor','magnetometer sensor']
print ('- Implement also a ',sensors[ones])
color=int(number)%10
colors=['RED','YELLOW','LIGHTGREEN','PURPLE','YELLOW','PINK','CRIMSON','ORANGE','KHAKI','BROWN']
print ('- Make the body of the robot the color : ',colors[color])
print ('\nMake sure you can read out the sensor with a subscriber.cc YOU have made/adapted.')
print ('Make a screenshot of your running robot (so it has left its start position) with the container showing the values of your subscriber')
