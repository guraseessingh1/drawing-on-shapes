import cv2

image = cv2.imread("assets/videocollage2.jpg")

resized = cv2.resize(image,(600,700))

#straight line
starting_point = (25,35)
ending_point = (300,650)
color = (55,32,75)
thickness = 12
new = cv2.line(resized,starting_point,ending_point,color,thickness)

#drawing rectangle
left_top = (25,35)
bottom_right = (520,150)
color = (25,15,220)
thickness = 8
new = cv2.rectangle(resized,left_top,bottom_right,color,thickness)

#circle
center_point = (300,350)
radius = 55
color = (150,150,150)
thickness = 6
new = cv2.circle(resized,center_point,radius,color,thickness)

#filled rectangle
top_left = (150,75)
bottom_right = (250,120)
color = (0,0,0)
thickness  = -3

new = cv2.rectangle(resized,top_left,bottom_right,color,thickness)

#filled circle

center_point = (120,400)
radius = 80
colour = (255,0,45)
thickness = -5

new = cv2.circle(resized,center_point,radius,color,thickness)

cv2.imshow("Resized image",new)


cv2.waitKey()
cv2.destroyAllWindows()