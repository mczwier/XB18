#!/usr/bin/env python

import sys

with open(sys.argv[1], 'rt') as infile:
    for line in infile:
        if line.startswith('==>'):
            fields = line.split()
            outfilename = fields[1]
            natoms = int(infile.readline().strip())
            print('writing {:d} atoms to {:s}'.format(natoms, outfilename))
            with open(outfilename, 'wt') as outfile:
                outfile.write('{:d}\n'.format(natoms))
                infile.readline(); outfile.write('\n')
                while True:
                    line = infile.readline().rstrip()
                    if line:
                        outfile.write(line)
                        outfile.write('\n')
                    else:
                        break
