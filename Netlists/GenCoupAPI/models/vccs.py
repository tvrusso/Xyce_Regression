import numpy as np
from BaseDevice import BaseDevice

class Device(BaseDevice):
    
    def processPythonParams(self):
        # minimum implementation is to return an empty dictionary
        p_params = {}
        p_params['nodePos']   = 0
        p_params['nodeNeg']   = 1
        p_params['controlNodePos'] = 2
        p_params['controlNodeNeg']  = 3
        self.pythonParamsMerge(p_params)
    
    def getArraySizes(self):
        sizes_dict = super().getArraySizes()
        sizes_dict['B']=[0,]
        sizes_dict['Q']=[0,]
        sizes_dict['dQdX']=[0,0]
        return sizes_dict
    
    def getJacStampSize(self):
        # minimum implementation is to return a size 0 numpy array of ints
    
        nodePos   = self.i_params["nodePos"]
        nodeNeg   = self.i_params["nodeNeg"]
    
        # There are four variables, the two external and two internal:
        row_sizes = np.zeros(shape=(4,),dtype='i4')
        row_sizes[nodePos]   = 2
        row_sizes[nodeNeg]   = 2
    
        return row_sizes
    
    
    def setJacStamp(self, jacStamp, b_params, d_params, i_params, s_params):
    
        nodePos   = self.i_params["nodePos"]
        nodeNeg   = self.i_params["nodeNeg"]
        controlNodePos = self.i_params["controlNodePos"]
        controlNodeNeg = self.i_params["controlNodeNeg"]
    
        jacStamp[nodePos][0] = controlNodePos;
        jacStamp[nodePos][1] = controlNodeNeg;
        jacStamp[nodeNeg][0] = controlNodePos;
        jacStamp[nodeNeg][1] = controlNodeNeg;
    
        return 1
    
    def computeXyceVectors(self, fSV, solV, stoV, staV, deviceOptions, solverState,
            origFlag, F, Q, B, dFdX, dQdX, dFdXdVp, dQdXdVp, 
            b_params, d_params, i_params, s_params):
    
        # get nextSolutionVariables which is index 0 of solV
        solV = solV[0]
        nodePos   = self.i_params["nodePos"]
        nodeNeg   = self.i_params["nodeNeg"]
        controlNodePos = self.i_params["controlNodePos"]
        controlNodeNeg = self.i_params["controlNodeNeg"]
    
        Vd = solV[controlNodePos]-solV[controlNodeNeg]
        transConductance_ = self.d_params["TRANSCONDUCTANCE"]
        current = transConductance_ * Vd

        F[nodePos] = current
        F[nodeNeg] = -current
    
        dFdX[nodePos][nodePos] = 0
        dFdX[nodePos][nodeNeg] = 0
        dFdX[nodePos][controlNodePos] = transConductance_
        dFdX[nodePos][controlNodeNeg] = -transConductance_
        dFdX[nodeNeg][nodePos] = 0
        dFdX[nodeNeg][nodeNeg] = 0
        dFdX[nodeNeg][controlNodePos] = -transConductance_
        dFdX[nodeNeg][controlNodeNeg] = transConductance_
        dFdX[controlNodePos][nodePos] = 0.0
        dFdX[controlNodePos][nodeNeg] = 0.0
        dFdX[controlNodePos][controlNodePos] = 0.0
        dFdX[controlNodePos][controlNodeNeg] = 0.0
        dFdX[controlNodeNeg][nodePos] = 0.0
        dFdX[controlNodeNeg][nodeNeg] = 0.0
        dFdX[controlNodeNeg][controlNodePos] = 0.0
        dFdX[controlNodeNeg][controlNodeNeg] = 0.0
