import psycopg2
from psycopg2.extras import DictCursor


conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def create_post(connection, post_data):
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO posts (title, content, author_id) VALUES (%s, %s, %s) RETURNING id",
            (post_data['title'], post_data['content'], post_data['author_id'])
        )
        connection.commit()
        return cursor.fetchone()[0]
def add_comment(connection, comment_data):
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO comments (post_id, author_id, content) VALUES (%s, %s, %s) RETURNING id",
            (comment_data['post_id'], comment_data['author_id'], comment_data['content'])
        )
        connection.commit()
        return cursor.fetchone()[0]
def get_latest_posts(connection, limit):
    with connection.cursor(cursor_factory=DictCursor) as cursor:
        cursor.execute("""
            SELECT * FROM posts 
            ORDER BY created_at DESC 
            LIMIT %s
        """, (limit,))
        posts = cursor.fetchall()
        result = []
        for post in posts:
            cursor.execute("""
                SELECT * FROM comments 
                WHERE post_id = %s 
                ORDER BY created_at ASC
            """, (post['id'],))
            comments = cursor.fetchall()
            post_dict = {
                'id': post['id'],
                'title': post['title'],
                'content': post['content'],
                'author_id': post['author_id'],
                'created_at': post['created_at'],
                'comments': []
            }
            for comment in comments:
                post_dict['comments'].append({
                    'id': comment['id'],
                    'author_id': comment['author_id'],
                    'content': comment['content'],
                    'created_at': comment['created_at']
                })
            result.append(post_dict)
        return result
# END
