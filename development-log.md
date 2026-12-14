Initial Commit IceCreamBaby 07/11/2026 14:59
Created the README file

Feat: Fast API set up and testing for landing Dara 07/11/2026 22:14
Created bare FAST APi set up and a testing endpoint. 
This test doesn't use temporary file path so actually creates
the database once it's added

Feat: Add database and models with no testing/integration Dara 11/11/2026 19:21
Created all the models needed in seperate files
According to inital plan excluding the ropic model

Fix: uniform Base import Dara 11/11/2026 19:23
Fix data to import base from init. 
(I thought it might be useful in case I neede to mock something

Fix: update imports for tests Dara 11/11/2026 22:14
Not a meaningful commit. During testing I needed to fix some commit

Fix: use class values for fk Dara 11/11/2026 22:54
Not a meaningful commit. During testing 
I figured out some issues with how i defined forign keys

Feat: add db test to experiment with joins for db Dara 11/11/2026 22:54
According to my play I wanted to 

Fix: foreign key update Dara 18/11/2026 21:15

Feat: Add copied auth pathways Dara 18/11/2026 21:18

Fix: add missing connectors for Auth Dara 18/11/2026 21:21

Feat: add placeholder tests for auth Dara 18/11/2026 21:40
Use .env file to store secret but manually coping it to command line
TODO: add to gitignore


Feat: add tests for registering and login Dara 22/11/2026 18:22
Add first required test use case

Feat: add tests and code to add posts Dara 22/11/2026 18:28
Crete tests to add posts
Adjust conf test to return API and db session generator

Fix: use username from token and create proper response for post Dara 22/11/2026 18:55


Feat: rough draft for browsing posts from topics Dara 25/11/2026 20:46


Fix: update posts to add reaction counts and post_id Dara 25/11/2026 23:12

Feat: add reactions to post Dara 25/11/2026 23:13

Feat: add comments to post Dara 26/11/2026 00:06


Feat: update get requests for browsing posts Dara 01/12/2026 02:02

Feat: add new topic endpoint and development log

Fix: Modify logic to align with requirements
Fix requests to rename variables
Add required responses including a like count, username etc to posts
Remove piazza_posts/ prefix to align with requirements
I was having trouble with getting the responsemodel to accept a bare list,
so I embedded inside of "posts"
Have topics also use the same response model
Make sure comments and reaction can't be added to expired posts
Change ts types in posts to DateTime to allow native comaprisons
TODO: add asserts inside of set up code to make source of errors clear


fix: Debug GKE resources to deploy on k8
Rough draft for files in RoughDraft folder as I was debugging
Have tried to keep files outside up to date but saved copied in case 
I missed anything or had trouble recreating fixes

fix: Rename and reorder test for clarity
In particular the required test cases need to be more descriptive
Also noticed that tech posts were not remaining live so changed the dates to ensure that
was fixed
Finally updated the post requests to use a TZ

fix Update docker and deployment files to update after rough drafts
fix: Remove GKE evidence
fix: Add correct docker image to README