from solution import Twitter


def test_example():
    twitter = Twitter()
    twitter.postTweet(1, 5)
    assert twitter.getNewsFeed(1) == [5]
    twitter.follow(1, 2)
    twitter.postTweet(2, 6)
    assert twitter.getNewsFeed(1) == [6, 5]
    twitter.unfollow(1, 2)
    assert twitter.getNewsFeed(1) == [5]


def test_feed_shows_the_ten_newest():
    twitter = Twitter()
    twitter.follow(1, 2)
    for tweet in range(12):
        twitter.postTweet(1 + tweet % 2, tweet)
    assert twitter.getNewsFeed(1) == [11, 10, 9, 8, 7, 6, 5, 4, 3, 2]
    assert twitter.getNewsFeed(3) == []
