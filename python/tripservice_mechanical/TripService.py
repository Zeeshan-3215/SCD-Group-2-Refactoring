from typing import List
from TripDAO import TripDAO
from UserSession import UserSession
from UserNotLoggedInException import UserNotLoggedInException


class TripService(object):
    """Returns a user's trips, but only to a logged-in friend."""
    def __init__(self, user_session=None, trip_dao=None):
        self._user_session = user_session
        self._trip_dao = trip_dao

    def get_trips_by_user(self, user):
      """Raise UserNotLoggedInException if nobody is logged in;
        return [] when the viewer is not a friend of `user`."""
      viewer = self._current_user()
      if not viewer:
        raise UserNotLoggedInException()
      if not user.is_friend_with(viewer):
        return []
      return self._trips_of(user)

    def _current_user(self):
        session = self._user_session or UserSession.get_instance()
        return session.get_logged_user()

    def _trips_of(self, user):
        dao = self._trip_dao or TripDAO
        return dao.find_trips_by_user(user)