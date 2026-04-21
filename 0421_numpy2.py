import numpy as np

##ベクトル演算の演習
# (1)行列の作成
a = np.array([[1], [1], [1], [1], [1]],dtype=float)
#dtype=floatを入れないと小数点以下が切り捨てられる！
print(a)
print(type(a))
print(a.shape)

#(2)
a[2] = 3.14
print(a[2])

#(3)
b = a
print(b.T)

#(4)
print(np.dot(a,b.T))

#(5)
print(np.random.rand(10,1))

##行列演算の演習行列演算の演習
#(6)
#np.random.normal(loc=平均, scale=標準偏差, size=形)
c = np.random.normal(10,2,(2,5))
print(c)

#(7)
print(c[:,2])

#(8)
print(c[:,3:5])

#(9)
d = np.random.rand(5,2)
print(d)
print(np.dot(c,d))