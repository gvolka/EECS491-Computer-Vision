import numpy as np
import matplotlib.pyplot as plt
from skimage import io

seq1 = {'I1': io.imread('data/image/seq1/frame1.png'),
        'I2': io.imread('data/image/seq1/frame3.png'),
        'U' : np.loadtxt('data/flow/seq1/flow3.u', dtype='double', delimiter=','),
        'V' : np.loadtxt('data/flow/seq1/flow3.v', dtype='double', delimiter=',')}
rubic = {'I1':io.imread('data/rubic/rubic.0.png'),
        'I2':io.imread('data/rubic/rubic.5.png')}
sphere= {'I1': io.imread('data/sphere/sphere.1.png'),
        'I2': io.imread('data/sphere/sphere.3.png')}
I = np.random.rand(128, 128)
synth = {'I1': I[0:100, 0:100], 
         'I2': I[2:102, 2:102]}

def quiver(I, X, Y, U, V, scale):
    fig, ax = plt.subplots(figsize=(10, 10), dpi=80)
    ax.imshow(I, cmap='gray')
    ax.quiver(X, Y, U*scale, V*scale, color='red', angles='xy',scale_units='xy', scale=1)
    ax.set_aspect('equal')
    plt.show()

def FullSearch(I1, I2, mbSize,p):
    row = I1.shape[0]
    col = I2.shape[1]
    A = row * col
    B = mbSize**2
    C = A//B
    blockcenter = np.zeros([2,C])
    vectors = np.zeros((2,C))
    costs = np.ones((2*p+1, 2*p+1))*65537
    computations = 0
    mbcount = 1
    for i in range(0,row-mbSize,mbSize):
        for j in range(0,col-mbSize,mbSize):
            for m in range (-p,p):
                for n in range (-p,p):
                    refBlkVer = i+m
                    refBlkHor = j+n
                    if ((refBlkVer < 0 or refBlkVer + mbSize > row)or(refBlkHor <0 or refBlkHor + mbSize > col)):
                        continue

                        err = 0
    for i in range (n-2):
        for j in range(n-2):
            err = err + np.abs((currentBlk[i,j] - refBlk[i,j]))
    cost = err / (n*n)
                    costs[m+p+1,n+p+1] = costFuncMAD(I2[i:i+mbSize,j:j+mbSize],
                                                     I1[refBlkVer:refBlkVer+mbSize,refBlkHor:refBlkHor+mbSize],
                                                     mbSize)
                    computations = computations + 1
            blockcenter[0,mbcount] = i+p
            blockcenter[1,mbcount] = j+p            
            dx, dy, min0 = minCost(costs)
            vectors[0,mbcount] = dy-p-1
            vectors[1,mbcount] = dx-p-1
            mbcount = mbcount + 1
            costs = np.ones((2*p + 1, 2*p +1)) * 65537
    motionVect = vectors
    FScomputations = computations/(mbcount)
    return motionVect, FScomputations, blockcenter

def costFuncMAD(currentBlk,refBlk, n):
    err = 0
    for i in range (n-2):
        for j in range(n-2):
            err = err + np.abs((currentBlk[i,j] - refBlk[i,j]))
    cost = err / (n*n)
    return cost

def minCost (costs):
    row = costs.shape[0]
    col = costs.shape[1]
    min0 = 65537
    for i in range (row-1):
        for j in range (col-1):
            if (costs[i,j] < min0):
                min0 = costs[i,j]
                dx = j
                dy = i
    return dx, dy, min0

def Main(img_series):
    mbSize = 16
    p = 7
    motionVec, computations, blockcenter = FullSearch(img_series['I2'], img_series['I1'],mbSize,p)
    quiver(img_series['I1'],blockcenter[1,:],blockcenter[0,:],motionVec[1,:],motionVec[0,:],1)
    
Main(synth)
Main(seq1)
Main(sphere)
Main(rubic)