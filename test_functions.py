"""
Comprehensive test script to verify all Student Skill Tracking functionality
"""

from app.services import students_service, skills_service, analytics_service
from app.db.db import students, skills, analytics

def test_student_functions():
    """Test all student-related functions"""
    print("\n" + "="*50)
    print("Testing Student Functions")
    print("="*50)
    
    # Test create_student
    print("\n1. Testing create_student...")
    student1 = students_service.create_student("John Doe", "john@example.com", 20)
    print(f"   ✅ Created: {student1.name} (ID: {student1.id})")
    assert student1.id == 1
    assert student1.name == "John Doe"
    
    student2 = students_service.create_student("Jane Smith", "jane@example.com", 22)
    print(f"   ✅ Created: {student2.name} (ID: {student2.id})")
    
    # Test get_all_students
    print("\n2. Testing get_all_students...")
    all_students = students_service.get_all_students()
    print(f"   ✅ Retrieved {len(all_students)} students")
    assert len(all_students) == 2
    
    # Test get_student_by_id
    print("\n3. Testing get_student_by_id...")
    retrieved = students_service.get_student_by_id(1)
    print(f"   ✅ Retrieved: {retrieved.name}")
    assert retrieved.name == "John Doe"
    
    # Test not found
    not_found = students_service.get_student_by_id(999)
    print(f"   ✅ Non-existent student returns: {not_found}")
    assert not_found is None
    
    # Test update_student
    print("\n4. Testing update_student...")
    updated = students_service.update_student(student1, "John Updated", "john.new@example.com", 21)
    print(f"   ✅ Updated: {updated.name}, Email: {updated.email}, Age: {updated.age}")
    assert updated.name == "John Updated"
    assert updated.email == "john.new@example.com"
    assert updated.age == 21
    
    # Test partial update
    updated2 = students_service.update_student(student2, None, None, 23)
    print(f"   ✅ Partial update - Age changed to: {updated2.age}")
    assert updated2.name == "Jane Smith"
    assert updated2.age == 23
    
    return student1, student2

def test_skill_functions():
    """Test all skill-related functions"""
    print("\n" + "="*50)
    print("Testing Skill Functions")
    print("="*50)
    
    # Test create_skill
    print("\n1. Testing create_skill...")
    skill1 = skills_service.create_skill("Python")
    print(f"   ✅ Created: {skill1.name} (ID: {skill1.id})")
    assert skill1.id == 1
    assert skill1.name == "Python"
    
    skill2 = skills_service.create_skill("JavaScript")
    print(f"   ✅ Created: {skill2.name} (ID: {skill2.id})")
    
    skill3 = skills_service.create_skill("Data Science")
    print(f"   ✅ Created: {skill3.name} (ID: {skill3.id})")
    
    # Test get_all_skills
    print("\n2. Testing get_all_skills...")
    all_skills = skills_service.get_all_skills()
    print(f"   ✅ Retrieved {len(all_skills)} skills")
    assert len(all_skills) == 3
    
    # Test get_skill_by_id
    print("\n3. Testing get_skill_by_id...")
    retrieved = skills_service.get_skill_by_id(1)
    print(f"   ✅ Retrieved: {retrieved.name}")
    assert retrieved.name == "Python"
    
    # Test update_skill
    print("\n4. Testing update_skill...")
    updated = skills_service.update_skill(skill1, "Python 3")
    print(f"   ✅ Updated: {updated.name}")
    assert updated.name == "Python 3"
    
    return skill1, skill2, skill3

def test_analytics_functions(student1, student2, skill1, skill2, skill3):
    """Test all analytics-related functions"""
    print("\n" + "="*50)
    print("Testing Analytics Functions")
    print("="*50)
    
    # Test create_analytics
    print("\n1. Testing create_analytics...")
    analytics1 = analytics_service.create_analytics(student1.id, skill1.id, 85, 90)
    print(f"   ✅ Created analytics record (ID: {analytics1.id})")
    assert analytics1.student_id == student1.id
    assert analytics1.skill_id == skill1.id
    
    analytics2 = analytics_service.create_analytics(student1.id, skill2.id, 75, 80)
    print(f"   ✅ Created analytics record (ID: {analytics2.id})")
    
    analytics3 = analytics_service.create_analytics(student2.id, skill1.id, 90, 95)
    print(f"   ✅ Created analytics record (ID: {analytics3.id})")
    
    analytics4 = analytics_service.create_analytics(student2.id, skill3.id, 88, 92)
    print(f"   ✅ Created analytics record (ID: {analytics4.id})")
    
    # Test get_all_analytics
    print("\n2. Testing get_all_analytics...")
    all_analytics = analytics_service.get_all_analytics()
    print(f"   ✅ Retrieved {len(all_analytics)} analytics records")
    assert len(all_analytics) == 4
    
    # Test get_analytics_by_id
    print("\n3. Testing get_analytics_by_id...")
    retrieved = analytics_service.get_analytics_by_id(1)
    print(f"   ✅ Retrieved analytics record (ID: {retrieved.id})")
    assert retrieved.proficiency == 85
    
    # Test update_analytics
    print("\n4. Testing update_analytics...")
    updated = analytics_service.update_analytics(analytics1, 92, 95)
    print(f"   ✅ Updated: Proficiency={updated.proficiency}, Assessment={updated.assesment_score}")
    assert updated.proficiency == 92
    assert updated.assesment_score == 95
    
    # Test partial update
    updated2 = analytics_service.update_analytics(analytics2, 80, None)
    print(f"   ✅ Partial update: Proficiency={updated2.proficiency}, Assessment={updated2.assesment_score}")
    assert updated2.proficiency == 80
    assert updated2.assesment_score == 80
    
    # Test get_average_proficiency_per_student
    print("\n5. Testing get_average_proficiency_per_student...")
    avg_student1 = analytics_service.get_average_proficiency_per_student(student1.id)
    print(f"   ✅ Student 1 average proficiency: {avg_student1:.2f}%")
    # Student1 has 92 and 80 = average 86
    assert abs(avg_student1 - 86.0) < 0.01
    
    avg_student2 = analytics_service.get_average_proficiency_per_student(student2.id)
    print(f"   ✅ Student 2 average proficiency: {avg_student2:.2f}%")
    # Student2 has 90 and 88 = average 89
    assert abs(avg_student2 - 89.0) < 0.01
    
    # Test get_top_3_students_by_assesment_score
    print("\n6. Testing get_top_3_students_by_assesment_score...")
    top_3 = analytics_service.get_top_3_students_by_assesment_score()
    print(f"   ✅ Retrieved top 3 students")
    print(f"      1st: {top_3[0].assesment_score}")
    print(f"      2nd: {top_3[1].assesment_score}")
    print(f"      3rd: {top_3[2].assesment_score}")
    assert len(top_3) == 3
    assert top_3[0].assesment_score >= top_3[1].assesment_score >= top_3[2].assesment_score
    
    # Test get_most_popular_skill
    print("\n7. Testing get_most_popular_skill...")
    most_popular_id = analytics_service.get_most_popular_skill()
    print(f"   ✅ Most popular skill ID: {most_popular_id}")
    # Skill 1 should appear 2 times (most popular)
    assert most_popular_id == skill1.id
    
    return analytics1, analytics2, analytics3, analytics4

def test_deletion_functions():
    """Test deletion functions"""
    print("\n" + "="*50)
    print("Testing Deletion Functions")
    print("="*50)
    
    initial_student_count = len(students)
    initial_skill_count = len(skills)
    initial_analytics_count = len(analytics)
    
    # Test delete_analytics
    print("\n1. Testing delete_analytics...")
    if analytics:
        to_delete = analytics[0]
        analytics_service.delete_analytics(to_delete)
        print(f"   ✅ Deleted analytics record (ID: {to_delete.id})")
        assert len(analytics) == initial_analytics_count - 1
    
    # Test delete_skill
    print("\n2. Testing delete_skill...")
    if skills:
        to_delete = skills[-1]
        skills_service.delete_skill(to_delete)
        print(f"   ✅ Deleted skill: {to_delete.name}")
        assert len(skills) == initial_skill_count - 1
    
    # Test delete_student
    print("\n3. Testing delete_student...")
    if students:
        to_delete = students[-1]
        students_service.delete_student(to_delete)
        print(f"   ✅ Deleted student: {to_delete.name}")
        assert len(students) == initial_student_count - 1

def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("STUDENT SKILL TRACKING - FUNCTION TEST SUITE")
    print("="*50)
    
    try:
        # Test basic functions
        student1, student2 = test_student_functions()
        skill1, skill2, skill3 = test_skill_functions()
        analytics1, analytics2, analytics3, analytics4 = test_analytics_functions(student1, student2, skill1, skill2, skill3)
        test_deletion_functions()
        
        print("\n" + "="*50)
        print("✅ ALL TESTS PASSED SUCCESSFULLY!")
        print("="*50)
        print("\nSummary:")
        print(f"  • Students: {len(students)}")
        print(f"  • Skills: {len(skills)}")
        print(f"  • Analytics Records: {len(analytics)}")
        print("\n" + "="*50)
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
