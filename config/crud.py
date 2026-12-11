
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models.contact import Contact
from models.message import PrivateMessage, FavoriteMessage
from models.notification import Notification
from models.user import User
from models.group import Group, GroupUser, GroupMessage


# PRIVATE MESSAGES

async def create_private_message(
    db: AsyncSession,
    sender_id: int,
    receiver_id: int,
    content: str
):
    db_message = PrivateMessage(
        sender_id=sender_id,
        receiver_id=receiver_id,
        content=content
    )

    db.add(db_message)
    await db.commit()
    await db.refresh(db_message)

    return db_message


async def get_private_messages(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(PrivateMessage).where(
            (PrivateMessage.sender_id == user_id) |
            (PrivateMessage.receiver_id == user_id)
        )
    )

    return result.scalars().all()


async def mark_message_as_read(
        db: AsyncSession,
        message_id: int,
        receiver_id: int):
    result = await db.execute(
        select(PrivateMessage).where(
            PrivateMessage.id == message_id,
            PrivateMessage.receiver_id == receiver_id
        )
    )

    db_message = result.scalar_one_or_none()

    if db_message is None:
        return None

    db_message.read = True

    await db.commit()
    await db.refresh(db_message)

    return db_message


# CONTACTS

async def add_contact(db: AsyncSession, user_id: int, contact_id: int):
    db_contact = Contact(
        user_id=user_id,
        contact_id=contact_id
    )

    db.add(db_contact)
    await db.commit()
    await db.refresh(db_contact)

    return db_contact


async def get_contacts(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(Contact).where(Contact.user_id == user_id)
    )

    return result.scalars().all()


async def delete_contact(db: AsyncSession, contact_id: int):
    result = await db.execute(
        select(Contact).where(Contact.id == contact_id)
    )

    db_contact = result.scalar_one_or_none()

    if db_contact is None:
        return None

    await db.delete(db_contact)
    await db.commit()

    return db_contact


# GROUPS

async def create_group(db: AsyncSession, name: str):
    db_group = Group(name=name)

    db.add(db_group)
    await db.commit()
    await db.refresh(db_group)

    return db_group


async def add_user_to_group(
    db: AsyncSession,
    group_id: int,
    user_id: int
):
    db_group_user = GroupUser(
        group_id=group_id,
        user_id=user_id
    )

    db.add(db_group_user)
    await db.commit()
    await db.refresh(db_group_user)

    return db_group_user


async def create_group_message(
    db: AsyncSession,
    group_id: int,
    sender_id: int,
    content: str
):
    db_group_message = GroupMessage(
        group_id=group_id,
        sender_id=sender_id,
        content=content
    )

    db.add(db_group_message)
    await db.commit()
    await db.refresh(db_group_message)

    return db_group_message


async def get_group_messages(db: AsyncSession, group_id: int):
    result = await db.execute(
        select(GroupMessage).where(
            GroupMessage.group_id == group_id
        )
    )

    return result.scalars().all()


# USER STATUS

async def set_user_status(
    db: AsyncSession,
    user_id: int,
    status: str
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    db_user = result.scalar_one_or_none()

    if db_user is None:
        return None

    db_user.status = status

    await db.commit()
    await db.refresh(db_user)

    return db_user


async def get_user_status(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    db_user = result.scalar_one_or_none()

    if db_user is None:
        return None

    return db_user.status


# NOTIFICATIONS

async def create_notification(
    db: AsyncSession,
    user_id: int,
    message: str
):
    db_notification = Notification(
        user_id=user_id,
        message=message
    )

    db.add(db_notification)
    await db.commit()
    await db.refresh(db_notification)

    return db_notification


async def get_notifications(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(Notification).where(
            Notification.user_id == user_id
        )
    )

    return result.scalars().all()


async def mark_notification_as_read(
    db: AsyncSession,
    notification_id: int
):
    result = await db.execute(
        select(Notification).where(
            Notification.id == notification_id
        )
    )

    db_notification = result.scalar_one_or_none()

    if db_notification is None:
        return None

    db_notification.read = 1

    await db.commit()
    await db.refresh(db_notification)

    return db_notification


# FAVORITE MESSAGES

async def add_favorite_message(
    db: AsyncSession,
    user_id: int,
    message_id: int
):
    db_favorite = FavoriteMessage(
        user_id=user_id,
        message_id=message_id
    )

    db.add(db_favorite)
    await db.commit()
    await db.refresh(db_favorite)

    return db_favorite


async def get_favorite_messages(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(FavoriteMessage).where(
            FavoriteMessage.user_id == user_id
        )
    )

    return result.scalars().all()


async def delete_favorite_message(
    db: AsyncSession,
    favorite_id: int
):
    result = await db.execute(
        select(FavoriteMessage).where(
            FavoriteMessage.id == favorite_id
        )
    )

    db_favorite = result.scalar_one_or_none()

    if db_favorite is None:
        return None

    await db.delete(db_favorite)
    await db.commit()

    return db_favorite


# USERS

async def get_user(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    return result.scalar_one_or_none()


async def update_user_profile(
    db: AsyncSession,
    user_id: int,
    name: str,
    email: str
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    db_user = result.scalar_one_or_none()

    if db_user is None:
        return None

    db_user.name = name
    db_user.email = email

    await db.commit()
    await db.refresh(db_user)

    return db_user
