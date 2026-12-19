"""
################################################################################
#                                   LICENSE                                    #
################################################################################
#   This file is part of libtmpyl.                                             #
#                                                                              #
#   libtmpyl is free software: you can redistribute it and/or modify it        #
#   under the terms of the GNU General Public License as published by          #
#   the Free Software Foundation, either version 3 of the License, or          #
#   (at your option) any later version.                                        #
#                                                                              #
#   libtmpyl is distributed in the hope that it will be useful,                #
#   but WITHOUT ANY WARRANTY; without even the implied warranty of             #
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the              #
#   GNU General Public License for more details.                               #
#                                                                              #
#   You should have received a copy of the GNU General Public License          #
#   along with libtmpyl.  If not, see <https://www.gnu.org/licenses/>.         #
################################################################################
#   Author:     Ryan Maguire                                                   #
#   Date:       December 19, 2026.                                             #
################################################################################
"""

# pylint: disable = c-extension-no-member
import tmpyl
import unittests

START = -1
END = 1
NUMBER = int(1E6)
FUNC0 = tmpyl.acos
FUNC1 = unittests.mpmath.acos
DTYPE = unittests.numpy.longdouble

unittests.unittest(START, END, NUMBER, FUNC0, FUNC1, dtype = DTYPE)
