import unittest
from User import User


class UserFriendshipTest(unittest.TestCase):
    def test_is_friend_with(self):
        a, b = User(), User()
        self.assertFalse(a.is_friend_with(b))
        a.addFriend(b)
        self.assertTrue(a.is_friend_with(b))