
file_read = open('codingal.txt','r')
print('File in read mode -')
print(file_read.read())
file_read.close()
file_write = open('codingal.txt','w')
file_write.write('file in rite progress')

file_write.write('python is hard htm is easy c++ is fun')

file_write.close()
file_append = open('codinagl.txt','a')
file_append.write('\n fille in apend')
file_append.write('python is hard html is easy and c++ is fun')

file_append.close()
