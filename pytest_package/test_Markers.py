# import pytest
#
# @pytest.mark.sanity
# def test_login():
#     print("Login Success")
#
# def test_signup():
#     print("Signup Success")
#
# @pytest.mark.sanity
# def test_logout():
#     print("Logout Success")
#################################################################################################

import pytest
#
# @pytest.mark.sanity
# @pytest.mark.smoke
# def test_login():
#     print("Login Success")
#
# @pytest.mark.sanity
# def test_signup():
#     print("Signup Success")
#
# @pytest.mark.sanity
# @pytest.mark.smoke
# def test_logout():
#     print("Logout Success")
#
# @pytest.mark.regression
# @pytest.mark.smoke
# @pytest.mark.sanity
# def test_reg():
#     print("Register Success")
#################################################################################################
#built in markers

#skip
#without adding reason

# def test_login():
#     print("Login Success")
#
# @pytest.mark.skip
# def test_signup():
#     print("Signup Success")
#
# def test_logout():
#     print("Logout Success")
#########################################################################################################
#skip --> adding reason with skip

# def test_login():
#     print("Login Success")
#
# @pytest.mark.skip(reason="reason is existing issue")
# def test_signup():
#     print("Signup Success")
#
# def test_logout():
#     print("Logout Success")
#########################################################################################################
# skip --> at class level
#
# @pytest.mark.skip
# class TestSample:
#
#     def test_login():
#         print("Login Success")
#
#     def test_signup():
#         print("Signup Success")
#
#     def test_logout():
#         print("Logout Success")
#########################################################################################################
# skip at class level with reason
#
# @pytest.mark.skip(reason="Issue exists")
# class TestSample:
#
#     def test_login():
#         print("Login Success")
#
#     def test_signup():
#         print("Signup Success")
#
#     def test_logout():
#         print("Logout Success")
#########################################################################################################
# skip --> with class but skip added for one attribute , not at class level
# class TestSample:
#
#     def test_login(self):
#         print("Login Success")
#
#     def test_signup(self):
#         print("Signup Success")
#
#     @pytest.mark.skip
#     def test_logout(self):
#         print("Logout Success")
#########################################################################################################
# skipif


# def test_login():
#     print("Login Success")
#
# #@pytest.mark.skipif(True,reason="existing issue")
# #@pytest.mark.skipif(reason="existing issue")
# #@pytest.mark.skipif(True)  # Error reason is mandatory
# @pytest.mark.skipif(False,reason="existing issue")
# def test_signup():
#     print("Signup Success")
#
# def test_logout():
#     print("Logout Success")
#################################################################################################
#
# @pytest.mark.skipif(True,reason="issue")
# class TestSample:
#     def test_login(self):
#         print("Login Success")
#
#     @pytest.mark.skipif(False,reason="already executed")    # it consider the class level marker
#     def test_signup(self):
#         print("Signup Success")
#
#     def test_logout(self):
#         print("Logout Success")
#################################################################################################
#parametrize

# @pytest.mark.parametrize("a,b" , [(10,20)])
# def test_add(a,b):
#     print(a+b)
#################################################################################################

# @pytest.mark.parametrize("a,b" , [(10,20),(20,20),(50,50)])
# def test_add(a,b):
#     print(a+b)
#################################################################################################

# @pytest.mark.parametrize("a,b" , [(10,20)])
# def test_add(a,b,c):
#     print(a+b+c)                #Error
#################################################################################################

# @pytest.mark.parametrize("a,b,c" , [(10,20,30)])
# def test_add(a,b):
#     print(a+b)              # Error
#################################################################################################
#xfail

@pytest.mark.xfail
def test_invalid_login():
    a = input("enter a alphabet: ")
    if a in ("aeiouAEIOU"):     #output is xpass
        print("Pass")
    else:               #output is xfail
        raise Exception





