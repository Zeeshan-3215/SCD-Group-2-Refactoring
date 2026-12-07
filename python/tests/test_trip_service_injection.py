"""Added in branch refactor/inject-dependencies: tests use plain fakes, no patching."""
import unittest

from UserNotLoggedInException import UserNotLoggedInException
from Trip import Trip
from TripService import TripService
from User import User


class FakeSession:
    def __init__(self, user):
        self._user = user

    def get_logged_user(self):
        return self._user


class FakeTripDAO:
    def __init__(self, trips):
        self._trips = trips

    def find_trips_by_user(self, user):
        return self._trips


class TripServiceInjectionTest(unittest.TestCase):

    def test_not_logged_in(self):
        service = TripService(FakeSession(None), FakeTripDAO([]))
        with self.assertRaises(UserNotLoggedInException):
            service.get_trips_by_user(User())

    def test_friend_sees_trips(self):
        me, other, trip = User(), User(), Trip()
        other.addFriend(me)
        service = TripService(FakeSession(me), FakeTripDAO([trip]))
        self.assertEqual([trip], service.get_trips_by_user(other))

    def test_stranger_sees_nothing(self):
        me, other = User(), User()
        service = TripService(FakeSession(me), FakeTripDAO([Trip()]))
        self.assertEqual([], service.get_trips_by_user(other))


