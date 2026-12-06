import os
import sys
import unittest
from unittest.mock import patch

# ---------------- NAMES: edit these to match your files ----------------
GET_TRIPS = "getTripsByUser"        # TripService method        (or get_trips_by_user)
ADD_FRIEND = "addFriend"            # User method               (or add_friend)
GET_INSTANCE = "getInstance"        # UserSession static method (or get_instance)
GET_LOGGED_USER = "getLoggedUser"   # UserSession method        (or get_logged_user)
FIND_TRIPS = "findTripsByUser"      # TripDAO static method     (or find_trips_by_user)
# -----------------------------------------------------------------------

# the kata uses plain imports, so put its folder on the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tripservice_mechanical"))

import TripService as ts_module
from Trip import Trip
from User import User
from UserNotLoggedInException import UserNotLoggedInException

TripService = ts_module.TripService


class TripServiceCharacterizationTest(unittest.TestCase):

    def setUp(self):
        self.logged_in = User()
        self.other = User()
        self.rome = Trip()
        self.paris = Trip()

    def _befriend(self, owner, friend):
        getattr(owner, ADD_FRIEND)(friend)

    def _get_trips(self, logged_user, trips_in_dao=()):
        with patch.object(ts_module, "UserSession") as session, \
             patch.object(ts_module, "TripDAO") as dao:
            getattr(session, GET_INSTANCE).return_value \
                .__getattr__(GET_LOGGED_USER).return_value = logged_user
            getattr(dao, FIND_TRIPS).return_value = list(trips_in_dao)
            return getattr(TripService(), GET_TRIPS)(self.other)

    def test_raises_when_nobody_is_logged_in(self):
        with self.assertRaises(UserNotLoggedInException):
            self._get_trips(logged_user=None)

    def test_returns_empty_list_when_users_are_not_friends(self):
        self._befriend(self.other, User())
        self.assertEqual([], self._get_trips(self.logged_in, [self.rome]))

    def test_returns_empty_list_when_other_user_has_no_friends(self):
        self.assertEqual([], self._get_trips(self.logged_in, [self.rome]))

    def test_returns_trips_when_users_are_friends(self):
        self._befriend(self.other, self.logged_in)
        self.assertEqual([self.rome, self.paris],
                         self._get_trips(self.logged_in, [self.rome, self.paris]))

    def test_returns_trips_when_logged_user_is_one_of_many_friends(self):
        self._befriend(self.other, User())
        self._befriend(self.other, self.logged_in)
        self._befriend(self.other, User())
        self.assertEqual([self.rome], self._get_trips(self.logged_in, [self.rome]))


if __name__ == "__main__":
    unittest.main()